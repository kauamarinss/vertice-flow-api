from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from app.api.contract_router import (  # noqa: E402
    ContractOperationMetadata,
    iter_app_routes,
    load_contract_snapshot,
)
from app.main import create_app  # noqa: E402

OUTPUT_PATH = REPO_ROOT / "docs" / "CONTRACT-COVERAGE.md"


def collect_implemented_operations() -> set[str]:
    app = create_app()
    snapshot = load_contract_snapshot()
    by_route: dict[tuple[str, str], str] = {
        (op.method, op.full_path): op.operation_id for op in snapshot.operations.values()
    }

    implemented: set[str] = set()
    for route in iter_app_routes(app):
        for method in route.methods or set():
            method_upper = method.upper()
            if method_upper in {"HEAD", "OPTIONS"}:
                continue
            matched_op = by_route.get((method_upper, route.path))
            if matched_op is not None:
                implemented.add(matched_op)
    return implemented


def render_markdown(
    operations: dict[str, ContractOperationMetadata],
    implemented: set[str],
) -> str:
    total = len(operations)
    done = len(implemented)
    pending = total - done
    pct = (done / total * 100.0) if total else 0.0

    sorted_ops = sorted(
        operations.values(),
        key=lambda item: (item.refinement, item.path, item.method),
    )
    by_module: dict[str, list[ContractOperationMetadata]] = defaultdict(list)
    for op in sorted_ops:
        by_module[op.module].append(op)

    lines: list[str] = [
        "# Cobertura do Contrato OpenAPI",
        "",
        "Arquivo gerado por `uv run python scripts/contract_coverage.py`.",
        "",
        "## Resumo",
        "",
        "| Métrica | Valor |",
        "| --- | ---: |",
        f"| Implementadas | {done} |",
        f"| Pendentes | {pending} |",
        f"| Total | {total} |",
        f"| Cobertura | {pct:.1f}% |",
        "",
        "## Por módulo",
        "",
        "| Módulo | Implementadas | Pendentes | Total |",
        "| --- | ---: | ---: | ---: |",
    ]

    for module_name, module_ops in sorted(by_module.items()):
        mod_total = len(module_ops)
        mod_done = sum(1 for op in module_ops if op.operation_id in implemented)
        mod_pending = mod_total - mod_done
        lines.append(f"| {module_name} | {mod_done} | {mod_pending} | {mod_total} |")

    lines.extend(
        [
            "",
            "## Operações",
            "",
            (
                "| Status | operationId | Método | Path | Acesso | "
                "Org Header | Idempotente | If-Match |"
            ),
            "| --- | --- | --- | --- | --- | :---: | :---: | :---: |",
        ]
    )

    for op in sorted_ops:
        status = "Implementada" if op.operation_id in implemented else "Pendente"
        org_hdr = "Sim" if op.org_header else "Não"
        idemp = "Sim" if op.idempotent else "Não"
        if_match = "Sim" if op.if_match else "Não"
        lines.append(
            f"| {status} | `{op.operation_id}` | `{op.method}` | `{op.full_path}` "
            f"| `{op.access}` | {org_hdr} | {idemp} | {if_match} |"
        )

    lines.append("")
    return "\n".join(lines)


def main() -> int:
    snapshot = load_contract_snapshot()
    implemented = collect_implemented_operations()
    markdown = render_markdown(snapshot.operations, implemented)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(markdown, encoding="utf-8")

    total = len(snapshot.operations)
    done = len(implemented)
    pending = total - done
    print(f"Cobertura do contrato: {done} de {total} implementadas ({pending} pendentes).")
    print(f"Relatório gravado em {OUTPUT_PATH.relative_to(REPO_ROOT)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
