from __future__ import annotations

import logging
from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.core.logging import get_request_id, reset_request_id, set_request_id

logger = logging.getLogger(__name__)

_HTTP_STATUS_TO_ERROR_CODE: dict[int, str] = {
    401: "UNAUTHORIZED",
    403: "FORBIDDEN",
    404: "NOT_FOUND",
    405: "NOT_FOUND",
    409: "INVALID_STATE",
    422: "VALIDATION_ERROR",
    429: "RATE_LIMITED",
    503: "SERVICE_UNAVAILABLE",
}


class FieldError(BaseModel):
    model_config = ConfigDict(extra="forbid")

    field: str
    message: str
    code: str | None = None


class ErrorEnvelope(BaseModel):
    model_config = ConfigDict(extra="forbid")

    code: str
    message: str
    request_id: str | None = None
    field_errors: list[FieldError] | None = None
    details: dict[str, Any] | None = None


class ApiError(Exception):
    def __init__(
        self,
        code: str,
        status: int,
        message: str,
        *,
        field_errors: list[FieldError] | None = None,
        details: dict[str, Any] | None = None,
        headers: dict[str, str] | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.status = status
        self.message = message
        self.field_errors = field_errors
        self.details = details
        self.headers = headers or {}


def _resolve_request_id(request: Request) -> str | None:
    ctx_request_id = get_request_id()
    if ctx_request_id:
        return ctx_request_id
    state_request_id = getattr(request.state, "request_id", None)
    if isinstance(state_request_id, str) and state_request_id:
        return state_request_id
    return None


def build_error_response(
    *,
    code: str,
    status: int,
    message: str,
    request_id: str | None = None,
    field_errors: list[FieldError] | None = None,
    details: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
) -> JSONResponse:
    envelope = ErrorEnvelope(
        code=code,
        message=message,
        request_id=request_id,
        field_errors=field_errors if field_errors else None,
        details=details if details is not None else None,
    )
    response_headers = dict(headers or {})
    if request_id:
        response_headers.setdefault("X-Request-Id", request_id)
    return JSONResponse(
        status_code=status,
        content=envelope.model_dump(exclude_none=True),
        headers=response_headers,
    )


def _format_validation_field(loc: tuple[Any, ...]) -> str:
    parts = [str(part) for part in loc]
    if len(parts) > 1 and parts[0] in {"body", "query", "path", "header", "cookie"}:
        parts = parts[1:]
    return ".".join(parts) if parts else "body"


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(ApiError)
    async def handle_api_error(request: Request, exc: ApiError) -> JSONResponse:
        return build_error_response(
            code=exc.code,
            status=exc.status,
            message=exc.message,
            request_id=_resolve_request_id(request),
            field_errors=exc.field_errors,
            details=exc.details,
            headers=exc.headers,
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        field_errors = [
            FieldError(
                field=_format_validation_field(tuple(err.get("loc", ()))),
                message=str(err.get("msg", "Valor inválido.")),
                code=str(err.get("type", "validation_error")),
            )
            for err in exc.errors()
        ]
        return build_error_response(
            code="VALIDATION_ERROR",
            status=422,
            message="Erro de validação nos dados enviados.",
            request_id=_resolve_request_id(request),
            field_errors=field_errors,
        )

    @app.exception_handler(StarletteHTTPException)
    async def handle_http_exception(
        request: Request, exc: StarletteHTTPException
    ) -> JSONResponse:
        error_code = _HTTP_STATUS_TO_ERROR_CODE.get(exc.status_code, "INTERNAL_ERROR")
        if exc.status_code == 404:
            message = "Recurso não encontrado."
        elif isinstance(exc.detail, str) and exc.detail:
            message = exc.detail
        else:
            message = "Erro na requisição."
        headers = {str(k): str(v) for k, v in (exc.headers or {}).items()}
        return build_error_response(
            code=error_code,
            status=exc.status_code,
            message=message,
            request_id=_resolve_request_id(request),
            headers=headers,
        )

    @app.exception_handler(Exception)
    async def handle_unhandled_exception(request: Request, exc: Exception) -> JSONResponse:
        request_id = _resolve_request_id(request)
        token = set_request_id(request_id) if request_id and not get_request_id() else None
        try:
            logger.exception(
                "Exceção não tratada durante o processamento da requisição",
                exc_info=exc,
                extra={"method": request.method, "path": request.url.path},
            )
        finally:
            if token is not None:
                reset_request_id(token)
        return build_error_response(
            code="INTERNAL_ERROR",
            status=500,
            message="Erro interno do servidor.",
            request_id=request_id,
        )
