from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CONTRACT_DIR = REPO_ROOT / "contract"
FIXTURES_DST = CONTRACT_DIR / "fixtures"
OPENAPI_REL_PATH = Path("docs") / "openapi" / "vertice-v1.openapi.json"
FIXTURES_REL_PATH = Path("docs") / "contract-fixtures"
MODELS_OUTPUT = REPO_ROOT / "app" / "api" / "contract_models.py"
DEFAULT_SOURCE = REPO_ROOT.parent / "v-rtice-flow"

GENERATED_HEADER = (
    "# GERADO — não editar\n"
    "# Gerado automaticamente por scripts/sync_contract.py a partir de "
    "contract/vertice-v1.openapi.json"
)


def _run(cmd: list[str], *, cwd: Path | None = None) -> str:
    result = subprocess.run(  # noqa: S603
        cmd,
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip()


def _resolve_short_commit(source_dir: Path) -> str:
    git_exe = shutil.which("git")
    if git_exe is None:
        raise RuntimeError("Executável 'git' não encontrado no PATH.")
    return _run([git_exe, "-C", str(source_dir), "rev-parse", "--short", "HEAD"])


def _copy_contract_files(source_dir: Path) -> str:
    openapi_src = source_dir / OPENAPI_REL_PATH
    if not openapi_src.is_file():
        raise FileNotFoundError(
            f"Contrato OpenAPI não encontrado em {openapi_src}. "
            "Verifique se a etapa LV-57 foi concluída no frontend."
        )

    CONTRACT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(openapi_src, CONTRACT_DIR / "vertice-v1.openapi.json")

    fixtures_src = source_dir / FIXTURES_REL_PATH
    if FIXTURES_DST.exists():
        shutil.rmtree(FIXTURES_DST)
    FIXTURES_DST.mkdir(parents=True, exist_ok=True)

    if fixtures_src.is_dir():
        for item in sorted(fixtures_src.iterdir()):
            dst = FIXTURES_DST / item.name
            if item.is_dir():
                shutil.copytree(item, dst)
            else:
                shutil.copy2(item, dst)

    short_hash = _resolve_short_commit(source_dir)
    (CONTRACT_DIR / "SOURCE.txt").write_text(f"{short_hash}\n", encoding="utf-8")
    return short_hash


def _generate_models() -> None:
    openapi_path = CONTRACT_DIR / "vertice-v1.openapi.json"
    MODELS_OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        sys.executable,
        "-m",
        "datamodel_code_generator",
        "--input",
        str(openapi_path),
        "--input-file-type",
        "openapi",
        "--output",
        str(MODELS_OUTPUT),
        "--output-model-type",
        "pydantic_v2.BaseModel",
        "--use-annotated",
        "--enum-field-as-literal",
        "all",
        "--target-python-version",
        "3.12",
        "--use-standard-collections",
        "--use-union-operator",
        "--custom-file-header",
        GENERATED_HEADER,
    ]
    subprocess.run(cmd, cwd=REPO_ROOT, check=True)  # noqa: S603


def _clone_shallow(git_url: str, git_ref: str, target_dir: Path) -> None:
    git_exe = shutil.which("git")
    if git_exe is None:
        raise RuntimeError("Executável 'git' não encontrado no PATH.")
    cmd = [git_exe, "clone", "--depth", "1", "--branch", git_ref, git_url, str(target_dir)]
    subprocess.run(cmd, check=True)  # noqa: S603


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sincroniza o contrato OpenAPI e fixtures do frontend e gera modelos Pydantic."
    )
    parser.add_argument(
        "--source",
        default=os.environ.get("CONTRACT_SOURCE") or str(DEFAULT_SOURCE),
        help="Caminho local do repositório frontend (padrão: CONTRACT_SOURCE ou ../v-rtice-flow).",
    )
    parser.add_argument(
        "--git",
        dest="git_url",
        default=None,
        help="URL git do frontend para clone raso temporário quando --source não existir.",
    )
    parser.add_argument(
        "--ref",
        dest="git_ref",
        default="main",
        help="Branch ou tag para o clone raso quando --git for usado (padrão: main).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    source_path = Path(args.source).resolve()

    if source_path.is_dir():
        short_hash = _copy_contract_files(source_path)
    elif args.git_url:
        with tempfile.TemporaryDirectory(prefix="vertice-contract-") as tmp:
            clone_dir = Path(tmp) / "frontend"
            _clone_shallow(args.git_url, args.git_ref, clone_dir)
            short_hash = _copy_contract_files(clone_dir)
    else:
        raise FileNotFoundError(
            f"Diretório de origem do contrato não encontrado: {source_path}. "
            "Informe --source / CONTRACT_SOURCE ou --git <url> --ref <branch>."
        )

    _generate_models()
    print(f"Contrato sincronizado com sucesso (frontend commit {short_hash}).")
    print(f"Modelos gerados em {MODELS_OUTPUT.relative_to(REPO_ROOT)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
