# AGENTS.md — Vértice Flow API

## Regras globais

- **Ambiente:** Windows, PowerShell. Python 3.12, `uv`, FastAPI, Pydantic v2, SQLAlchemy 2 assíncrono + `asyncpg`, Alembic, PostgreSQL 16 (`docker compose` no desenvolvimento; Neon em produção).
- **Frontend somente leitura:** o repositório do frontend (`v-rtice-flow`) é somente leitura. Nos prompts, `frontend/<caminho>` indica um arquivo dele.
- **Contrato:** `contract/` vem do frontend por `uv run python scripts/sync_contract.py` e nunca é editado à mão. Erro no contrato vai para `docs/CONTRACT-ISSUES.md`, e o backend segue o contrato.
- **ContractRouter:** toda rota do contrato é registrada via `ContractRouter` com mesmo método, path e `operationId`; acesso, idempotência e `If-Match` vêm do snapshot. Campo opcional ausente é omitido, nunca `null`. Todo teste de API valida a resposta com `assert_contract_response`.
- **Multi-tenancy:** tabela de tenant tem `organization_id NOT NULL` + RLS; consulta de tenant só com `require_tenant`. Nenhum papel de aplicação (`vertice_app`, `vertice_platform`) possui `BYPASSRLS`.
- **Tipos e formatos:** centavos inteiros; decimais como string na API (`Decimal` por dentro); datas ISO-8601 UTC.
- **Domínio e auditoria:** regras de negócio ficam em `app/domain`, puras e testadas com `contract/fixtures` quando existirem. Toda mutação grava `audit_events` na mesma transação.
- **Proibido:** `# type: ignore` sem justificativa no comentário, desligar regra do `ruff` ou do `mypy`, apagar ou enfraquecer teste, segredo no repositório ou em log. Sem E2E (só na INT-02). Pode subir Postgres e API localmente para checagens pontuais, encerrando o que iniciou.
- **Autonomia:** resolva no código. Pare só para decisão de produto ou mudança de contrato.
- **Fechamento obrigatório:** `uv run ruff check .`, `uv run mypy app` e `uv run pytest -q` verdes; `uv run python scripts/contract_coverage.py`; commit com a mensagem indicada; push.

## Estrutura de pastas

```text
vertice-flow-api/
├── app/
│   ├── main.py                  # Factory create_app(), CORS, RequestIdMiddleware, handlers
│   ├── worker/                  # Jobs assíncronos e agendamentos (etapas futuras)
│   ├── core/                    # config, logging, errors, clock, ids (mypy strict)
│   ├── db/                      # base, engine, session, modelos ORM
│   ├── api/
│   │   ├── deps.py              # Dependências FastAPI (sessões, clock, settings, auth)
│   │   ├── contract_router.py   # ContractRouter e índice em memória do snapshot
│   │   ├── contract_models.py   # GERADO — modelos Pydantic v2 do OpenAPI
│   │   └── routers/             # health.py + routers de domínio
│   ├── domain/                  # Regras de negócio puras (mypy strict)
│   ├── services/                # Casos de uso / orquestração transacional
│   ├── engine/                  # Motor de execução de workflows
│   ├── connectors/              # Conectores externos
│   └── ai/                      # Provedores de IA e agentes
├── migrations/                  # Alembic (migrations/env.py e versions/)
├── contract/                    # GERADO — snapshot OpenAPI, fixtures e SOURCE.txt
├── scripts/
│   ├── sync_contract.py         # Sincroniza contrato/fixtures e regenera contract_models.py
│   └── contract_coverage.py     # Gera docs/CONTRACT-COVERAGE.md
├── tests/
│   ├── conftest.py              # Banco vertice_test migrado por sessão + rollback por teste
│   ├── unit/                    # Testes unitários puros
│   ├── api/                     # Testes HTTP com AsyncClient + assert_contract_response
│   ├── engine/                  # Testes do motor de execução
│   ├── contract/                # Conformidade de rotas e helper assert_contract_response
│   └── db/                      # Testes de papéis, RLS e persistência
├── docker/
│   └── postgres/init.sql        # Papéis vertice_migrator, vertice_app, vertice_platform
├── docs/
│   ├── CONTRACT-COVERAGE.md     # Cobertura gerada das operações do contrato
│   └── CONTRACT-ISSUES.md       # Registro de divergências encontradas no contrato
└── .github/workflows/ci.yml     # Pipeline de CI
```

## Comandos

```powershell
# Dependências
uv sync

# Postgres local (desenvolvimento e testes)
docker compose up -d
docker compose down

# Migrations
uv run alembic upgrade head

# Sincronizar contrato do frontend (usa CONTRACT_SOURCE ou ../v-rtice-flow)
uv run python scripts/sync_contract.py
# Ou a partir de repositório git remoto:
uv run python scripts/sync_contract.py --git <url> --ref <branch>

# Atualizar relatório de cobertura do contrato
uv run python scripts/contract_coverage.py

# Qualidade e testes
uv run ruff check .
uv run mypy app
uv run pytest -q

# Subir API localmente (encerre após checagens pontuais)
uv run uvicorn app.main:create_app --factory --host 127.0.0.1 --port 8000
```
