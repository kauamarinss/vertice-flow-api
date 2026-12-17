from __future__ import annotations

from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.routing import APIRoute
from pydantic import BaseModel

from app.api import contract_models
from app.api.contract_router import (
    ContractRouter,
    get_contract_index,
    get_contract_snapshot,
    iter_app_routes,
)
from app.main import create_app
from tests.contract.helpers import assert_contract_response, assert_error_envelope

ALLOWED_NON_CONTRACT_PATHS = frozenset(
    {
        "/healthz",
        "/readyz",
        "/openapi.json",
        "/docs",
        "/docs/oauth2-redirect",
        "/redoc",
    }
)


def test_snapshot_contains_125_operations_under_api_v1() -> None:
    snapshot = get_contract_snapshot()
    assert snapshot.api_prefix == "/api/v1"
    assert len(snapshot.operations) == 125

    index = get_contract_index()
    assert len(index) == 125
    sample = index["updateGlobalConnectorAvailability"]
    assert sample.method == "PATCH"
    assert sample.full_path == "/api/v1/admin/connectors/{slug}/availability"
    assert sample.success_status == 200
    assert sample.access == "super_admin"
    assert sample.org_header is False
    assert sample.idempotent is False
    assert sample.if_match is False
    assert sample.module
    assert sample.refinement == "5.7"


def test_every_registered_app_route_exists_in_contract_snapshot() -> None:
    app = create_app()
    snapshot = get_contract_snapshot()
    allowed_contract_routes = snapshot.all_route_keys()

    for route in iter_app_routes(app):
        if route.path in ALLOWED_NON_CONTRACT_PATHS:
            continue

        for method in route.methods or set():
            method_upper = method.upper()
            if method_upper in {"HEAD", "OPTIONS"}:
                continue
            assert (method_upper, route.path) in allowed_contract_routes, (
                f"Rota registrada fora do contrato: {method_upper} {route.path}"
            )


def test_contract_router_registers_known_operation_and_copies_metadata() -> None:
    router = ContractRouter()

    class DummyResponse(BaseModel):
        value: str
        optional_value: str | None = None

    @router.operation("updateGlobalConnectorAvailability", response_model=DummyResponse)
    async def dummy_handler(slug: str) -> DummyResponse:
        return DummyResponse(value=slug)

    test_app = FastAPI()
    test_app.include_router(router)

    routes = [
        r
        for r in iter_app_routes(test_app)
        if r.operation_id == "updateGlobalConnectorAvailability"
    ]
    assert len(routes) == 1
    route = routes[0]
    assert route.path == "/api/v1/admin/connectors/{slug}/availability"
    assert "PATCH" in route.methods
    assert route.status_code == 200
    assert route.response_model_exclude_unset is True
    assert route.openapi_extra is not None
    assert route.openapi_extra["x-vertice-access"] == "super_admin"


def test_contract_router_supports_operation_variants() -> None:
    router = ContractRouter()

    @router.operation("upsertRole", variant="update")
    async def update_role_variant(id: str) -> dict[str, str]:
        return {"id": id}

    routes = [r for r in router.routes if isinstance(r, APIRoute)]
    assert len(routes) == 1
    assert routes[0].path == "/api/v1/roles/{id}"
    assert "PUT" in routes[0].methods
    assert routes[0].status_code == 200


def test_contract_router_fails_on_unknown_operation_id() -> None:
    router = ContractRouter()

    with pytest.raises(KeyError, match="operacaoInexistente"):

        @router.operation("operacaoInexistente")
        async def _unused() -> dict[str, str]:
            return {}


def test_assert_contract_response_validates_strict_error_envelope() -> None:
    valid_422 = {
        "code": "VALIDATION_ERROR",
        "message": "Dados inválidos.",
        "request_id": "req_01TEST",
        "field_errors": [
            {"field": "availability", "message": "Campo obrigatório.", "code": "missing"}
        ],
    }
    assert_contract_response("updateGlobalConnectorAvailability", 422, valid_422)
    assert_error_envelope(valid_422)

    # Campo opcional como null deve falhar no schema estrito
    invalid_null = {
        "code": "VALIDATION_ERROR",
        "message": "Dados inválidos.",
        "field_errors": None,
    }
    with pytest.raises(AssertionError):
        assert_contract_response("updateGlobalConnectorAvailability", 422, invalid_null)

    # Propriedade extra deve falhar (additionalProperties: false)
    invalid_extra = {
        "code": "VALIDATION_ERROR",
        "message": "Dados inválidos.",
        "unexpected": True,
    }
    with pytest.raises(AssertionError):
        assert_error_envelope(invalid_extra)


def test_contract_models_generated_header_and_import() -> None:
    models_path = Path(contract_models.__file__)
    first_line = models_path.read_text(encoding="utf-8").splitlines()[0]
    assert "GERADO" in first_line
    assert hasattr(contract_models, "ErrorEnvelope")
