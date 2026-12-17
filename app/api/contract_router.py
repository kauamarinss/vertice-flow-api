from __future__ import annotations

import json
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

from fastapi import APIRouter, FastAPI
from fastapi.routing import APIRoute

CONTRACT_SNAPSHOT_PATH = (
    Path(__file__).resolve().parent.parent.parent / "contract" / "vertice-v1.openapi.json"
)
HTTP_METHODS = frozenset({"get", "post", "put", "patch", "delete", "options", "head"})


@dataclass(frozen=True, slots=True)
class ContractOperationVariant:
    name: str
    method: str
    path: str
    full_path: str
    success_status: int
    when: str | None = None


@dataclass(frozen=True, slots=True)
class ContractOperationMetadata:
    operation_id: str
    method: str
    path: str
    full_path: str
    success_status: int
    access: str
    org_header: bool
    idempotent: bool
    if_match: bool
    module: str
    refinement: str
    tags: tuple[str, ...]
    variants: tuple[ContractOperationVariant, ...]
    responses: dict[str, Any]
    raw_operation: dict[str, Any]


@dataclass(frozen=True, slots=True)
class ContractSnapshot:
    raw: dict[str, Any]
    api_prefix: str
    operations: dict[str, ContractOperationMetadata]

    def get(self, operation_id: str) -> ContractOperationMetadata:
        if operation_id not in self.operations:
            raise KeyError(
                f"operationId '{operation_id}' não existe no snapshot do contrato OpenAPI."
            )
        return self.operations[operation_id]

    def all_route_keys(self) -> set[tuple[str, str]]:
        keys: set[tuple[str, str]] = set()
        for op in self.operations.values():
            keys.add((op.method, op.full_path))
            for variant in op.variants:
                keys.add((variant.method, variant.full_path))
        return keys


def _extract_success_status(responses: dict[str, Any]) -> int:
    success_codes = sorted(
        int(code) for code in responses if code.isdigit() and 200 <= int(code) < 300
    )
    if not success_codes:
        raise ValueError("Operação no contrato OpenAPI não possui status de sucesso 2xx.")
    return success_codes[0]


def _normalize_prefix(raw_prefix: str) -> str:
    prefix = raw_prefix.strip()
    if not prefix or prefix == "/":
        return ""
    if not prefix.startswith("/"):
        prefix = f"/{prefix}"
    return prefix.rstrip("/")


def load_contract_snapshot(snapshot_path: Path = CONTRACT_SNAPSHOT_PATH) -> ContractSnapshot:
    if not snapshot_path.is_file():
        raise FileNotFoundError(
            f"Snapshot OpenAPI não encontrado em {snapshot_path}. "
            "Execute 'uv run python scripts/sync_contract.py'."
        )

    raw = json.loads(snapshot_path.read_text(encoding="utf-8"))
    servers = raw.get("servers") or []
    raw_prefix = servers[0].get("url", "/api/v1") if servers else "/api/v1"
    api_prefix = _normalize_prefix(str(raw_prefix))

    operations: dict[str, ContractOperationMetadata] = {}
    for path, path_item in raw.get("paths", {}).items():
        if not isinstance(path_item, dict):
            continue
        for method, operation in path_item.items():
            method_lower = method.lower()
            if method_lower not in HTTP_METHODS or not isinstance(operation, dict):
                continue

            operation_id = operation.get("operationId")
            if not isinstance(operation_id, str) or not operation_id:
                raise ValueError(f"Operação {method.upper()} {path} sem operationId no contrato.")
            if operation_id in operations:
                raise ValueError(f"operationId duplicado no contrato: '{operation_id}'.")

            tags = tuple(str(tag) for tag in operation.get("tags", []))
            doc_section = str(operation.get("x-vertice-doc-section", ""))
            module = str(operation.get("x-vertice-module") or (tags[0] if tags else doc_section))
            refinement = str(operation.get("x-vertice-refinement") or doc_section)

            variants_list: list[ContractOperationVariant] = []
            for raw_variant in operation.get("x-vertice-variants", []) or []:
                v_path = str(raw_variant["path"])
                variants_list.append(
                    ContractOperationVariant(
                        name=str(raw_variant["name"]),
                        method=str(raw_variant["method"]).upper(),
                        path=v_path,
                        full_path=f"{api_prefix}{v_path}",
                        success_status=int(raw_variant.get("success_status", 200)),
                        when=str(raw_variant["when"]) if raw_variant.get("when") else None,
                    )
                )

            responses = operation.get("responses", {})
            operations[operation_id] = ContractOperationMetadata(
                operation_id=operation_id,
                method=method_lower.upper(),
                path=path,
                full_path=f"{api_prefix}{path}",
                success_status=_extract_success_status(responses),
                access=str(operation.get("x-vertice-access", "")),
                org_header=bool(operation.get("x-vertice-org-header", False)),
                idempotent=bool(operation.get("x-vertice-idempotent", False)),
                if_match=bool(operation.get("x-vertice-if-match", False)),
                module=module,
                refinement=refinement,
                tags=tags,
                variants=tuple(variants_list),
                responses=responses,
                raw_operation=operation,
            )

    return ContractSnapshot(raw=raw, api_prefix=api_prefix, operations=operations)


@lru_cache(maxsize=1)
def get_contract_snapshot() -> ContractSnapshot:
    return load_contract_snapshot()


def get_contract_index() -> dict[str, ContractOperationMetadata]:
    """Índice em memória operationId -> metadados do contrato."""
    return get_contract_snapshot().operations


def iter_app_routes(app: FastAPI) -> Iterator[Any]:
    """Itera todas as rotas efetivas da aplicação, incluindo routers aninhados."""
    for route in app.routes:
        if isinstance(route, APIRoute):
            yield route
        elif hasattr(route, "effective_route_contexts"):
            for ctx in route.effective_route_contexts():
                if hasattr(ctx, "path") and hasattr(ctx, "methods"):
                    yield ctx


class ContractRouter(APIRouter):
    """APIRouter que registra rotas estritamente a partir do snapshot OpenAPI."""

    def __init__(
        self,
        *,
        snapshot: ContractSnapshot | None = None,
        prefix: str | None = None,
        **kwargs: Any,
    ) -> None:
        self._snapshot = snapshot or get_contract_snapshot()
        resolved_prefix = self._snapshot.api_prefix if prefix is None else prefix
        super().__init__(prefix=resolved_prefix, **kwargs)

    @property
    def contract_index(self) -> dict[str, ContractOperationMetadata]:
        return self._snapshot.operations

    def operation(
        self,
        operation_id: str,
        *,
        variant: str | None = None,
        **route_kwargs: Any,
    ) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
        meta = self._snapshot.get(operation_id)

        if variant is None:
            path = meta.path
            method = meta.method
            status_code = meta.success_status
            fastapi_operation_id = meta.operation_id
        else:
            matched = next((v for v in meta.variants if v.name == variant), None)
            if matched is None:
                raise KeyError(
                    f"Variante '{variant}' não existe para operationId "
                    f"'{operation_id}' no contrato."
                )
            path = matched.path
            method = matched.method
            status_code = matched.success_status
            fastapi_operation_id = f"{meta.operation_id}__{variant}"

        openapi_extra = dict(route_kwargs.pop("openapi_extra", None) or {})
        openapi_extra["x-vertice-access"] = meta.access
        openapi_extra["x-vertice-org-header"] = meta.org_header
        openapi_extra["x-vertice-idempotent"] = meta.idempotent
        openapi_extra["x-vertice-if-match"] = meta.if_match
        openapi_extra["x-vertice-operation-id"] = meta.operation_id
        if variant is not None:
            openapi_extra["x-vertice-variant"] = variant

        route_kwargs.setdefault("status_code", status_code)
        route_kwargs.setdefault("response_model_exclude_unset", True)
        route_kwargs.setdefault("operation_id", fastapi_operation_id)
        if meta.tags and "tags" not in route_kwargs:
            route_kwargs["tags"] = list(meta.tags)

        return self.api_route(
            path,
            methods=[method],
            openapi_extra=openapi_extra,
            **route_kwargs,
        )
