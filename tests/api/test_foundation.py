from __future__ import annotations

import json
import logging

import pytest
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient
from pydantic import BaseModel, Field

from app.core.errors import ApiError
from app.core.logging import JsonLogFormatter
from tests.contract.helpers import assert_contract_response, assert_error_envelope


class SampleValidationPayload(BaseModel):
    name: str = Field(min_length=3)
    amount_cents: int = Field(ge=1)


async def test_healthz_returns_200_and_request_id_header(client: AsyncClient) -> None:
    response = await client.get("/healthz")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers.get("X-Request-Id")


async def test_readyz_checks_database_and_returns_200(client: AsyncClient) -> None:
    response = await client.get("/readyz")
    assert response.status_code == 200
    assert response.json() == {"status": "ready", "database": "ok"}


async def test_request_id_is_propagated_when_supplied(client: AsyncClient) -> None:
    custom_id = "req_custom_client_123"
    response = await client.get("/healthz", headers={"X-Request-Id": custom_id})
    assert response.status_code == 200
    assert response.headers["X-Request-Id"] == custom_id


async def test_unknown_route_returns_404_error_envelope(client: AsyncClient) -> None:
    response = await client.get(
        "/api/v1/rota-desconhecida",
        headers={"X-Request-Id": "req_404_test"},
    )
    assert response.status_code == 404
    body = response.json()
    assert_error_envelope(body)
    assert body["code"] == "NOT_FOUND"
    assert body["request_id"] == "req_404_test"
    assert "field_errors" not in body
    assert "details" not in body
    assert response.headers["X-Request-Id"] == "req_404_test"


async def test_validation_error_returns_422_envelope_with_field_errors(app: FastAPI) -> None:
    @app.post("/_test/validation")
    async def _test_validation_route(payload: SampleValidationPayload) -> dict[str, object]:
        return payload.model_dump()

    transport = ASGITransport(app=app, raise_app_exceptions=False)
    async with AsyncClient(transport=transport, base_url="http://testserver") as test_client:
        response = await test_client.post(
            "/_test/validation",
            json={"name": "a", "amount_cents": -5},
            headers={"X-Request-Id": "req_422_test"},
        )

    assert response.status_code == 422
    body = response.json()
    assert_error_envelope(body)
    assert_contract_response("updateGlobalConnectorAvailability", 422, body)
    assert body["code"] == "VALIDATION_ERROR"
    assert body["request_id"] == "req_422_test"
    assert "details" not in body

    fields = {err["field"]: err for err in body["field_errors"]}
    assert "name" in fields
    assert "amount_cents" in fields
    assert fields["name"]["code"]
    assert fields["name"]["message"]


async def test_api_error_returns_structured_envelope(app: FastAPI) -> None:
    @app.get("/_test/api-error")
    async def _test_api_error_route() -> None:
        raise ApiError(
            code="FORBIDDEN",
            status=403,
            message="Acesso negado ao recurso.",
        )

    transport = ASGITransport(app=app, raise_app_exceptions=False)
    async with AsyncClient(transport=transport, base_url="http://testserver") as test_client:
        response = await test_client.get(
            "/_test/api-error",
            headers={"X-Request-Id": "req_403_test"},
        )

    assert response.status_code == 403
    body = response.json()
    assert_error_envelope(body)
    assert body == {
        "code": "FORBIDDEN",
        "message": "Acesso negado ao recurso.",
        "request_id": "req_403_test",
    }


async def test_unhandled_exception_returns_500_without_stack_and_logs_stack(
    app: FastAPI,
    caplog: pytest.LogCaptureFixture,
) -> None:
    @app.get("/_test/boom")
    async def _test_boom_route() -> None:
        raise RuntimeError("falha secreta interna")

    formatter = JsonLogFormatter()
    transport = ASGITransport(app=app, raise_app_exceptions=False)
    with caplog.at_level(logging.ERROR):
        async with AsyncClient(transport=transport, base_url="http://testserver") as test_client:
            response = await test_client.get(
                "/_test/boom",
                headers={"X-Request-Id": "req_500_test"},
            )

    assert response.status_code == 500
    body = response.json()
    assert_error_envelope(body)
    assert body["code"] == "INTERNAL_ERROR"
    assert body["request_id"] == "req_500_test"
    assert "falha secreta interna" not in response.text
    assert "Traceback" not in response.text
    assert response.headers["X-Request-Id"] == "req_500_test"

    error_records = [rec for rec in caplog.records if rec.levelno >= logging.ERROR]
    assert error_records, "Esperado log de erro com stack trace para exceção não tratada."
    formatted_log = json.loads(formatter.format(error_records[-1]))
    assert "exception" in formatted_log
    assert "RuntimeError: falha secreta interna" in formatted_log["exception"]


async def test_cors_preflight_allows_contract_headers_and_exposes_headers(
    client: AsyncClient,
) -> None:
    response = await client.options(
        "/healthz",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": (
                "Content-Type, X-Organization-Id, X-CSRF-Token, Idempotency-Key, If-Match"
            ),
        },
    )
    assert response.status_code == 200
    assert response.headers.get("access-control-allow-origin") == "http://localhost:5173"
    assert response.headers.get("access-control-allow-credentials") == "true"

    allowed_headers = {
        h.strip().lower()
        for h in response.headers.get("access-control-allow-headers", "").split(",")
        if h.strip()
    }
    for required_header in (
        "content-type",
        "x-organization-id",
        "x-csrf-token",
        "idempotency-key",
        "if-match",
    ):
        assert required_header in allowed_headers

    get_response = await client.get(
        "/healthz",
        headers={"Origin": "http://localhost:5173"},
    )
    exposed_headers = {
        h.strip().lower()
        for h in get_response.headers.get("access-control-expose-headers", "").split(",")
        if h.strip()
    }
    for expected_exposed in ("x-request-id", "retry-after", "idempotent-replayed"):
        assert expected_exposed in exposed_headers
