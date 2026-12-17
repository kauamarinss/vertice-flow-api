from __future__ import annotations

from typing import Any

from jsonschema import Draft202012Validator

from app.api.contract_router import ContractSnapshot, get_contract_snapshot


def _validate_against_schema(
    schema: dict[str, Any],
    instance: Any,
    *,
    raw_spec: dict[str, Any],
    context_label: str,
) -> None:
    root_schema: dict[str, Any] = {
        **schema,
        "components": raw_spec.get("components", {}),
    }
    validator = Draft202012Validator(root_schema)
    errors = sorted(validator.iter_errors(instance), key=lambda err: list(err.absolute_path))
    if errors:
        formatted = "\n".join(
            f"  - {'/'.join(str(p) for p in err.absolute_path) or '<root>'}: {err.message}"
            for err in errors
        )
        raise AssertionError(
            f"Resposta incompatível com o contrato ({context_label}):\n{formatted}\n"
            f"Payload recebido: {instance!r}"
        )


def assert_error_envelope(
    body: Any,
    *,
    snapshot: ContractSnapshot | None = None,
) -> None:
    resolved_snapshot = snapshot or get_contract_snapshot()
    schema = {"$ref": "#/components/schemas/ErrorEnvelope"}
    _validate_against_schema(
        schema,
        body,
        raw_spec=resolved_snapshot.raw,
        context_label="ErrorEnvelope",
    )


def assert_contract_response(
    operation_id: str,
    status: int,
    body: Any,
    *,
    snapshot: ContractSnapshot | None = None,
) -> None:
    """Valida o corpo da resposta contra o JSON Schema (Draft 2020-12) do snapshot OpenAPI."""
    resolved_snapshot = snapshot or get_contract_snapshot()
    meta = resolved_snapshot.get(operation_id)

    status_key = str(status)
    response_spec = meta.responses.get(status_key) or meta.responses.get("default")
    if response_spec is None:
        raise AssertionError(
            f"Status {status} não declarado nas respostas de '{operation_id}' no contrato."
        )

    content = response_spec.get("content")
    if not content:
        if body not in (None, "", b""):
            raise AssertionError(
                f"Operação '{operation_id}' ({status}) não define corpo no contrato, "
                f"mas recebeu: {body!r}"
            )
        return

    json_media = content.get("application/json")
    if not json_media or "schema" not in json_media:
        raise AssertionError(
            f"Operação '{operation_id}' ({status}) não possui schema application/json no contrato."
        )

    _validate_against_schema(
        json_media["schema"],
        body,
        raw_spec=resolved_snapshot.raw,
        context_label=f"{operation_id} HTTP {status}",
    )
