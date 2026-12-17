from __future__ import annotations

import logging
import time
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.types import ASGIApp, Message, Receive, Scope, Send

from app.api.routers.health import router as health_router
from app.core.clock import Clock, SystemClock
from app.core.config import Settings, get_settings
from app.core.errors import register_exception_handlers
from app.core.ids import new_request_id
from app.core.logging import (
    configure_logging,
    reset_org_id,
    reset_request_id,
    reset_user_id,
    set_org_id,
    set_request_id,
    set_user_id,
)
from app.db.engine import DatabaseEngines

logger = logging.getLogger("app.http")

CONTRACT_ALLOWED_HEADERS = [
    "Content-Type",
    "Accept",
    "X-Organization-Id",
    "X-CSRF-Token",
    "Idempotency-Key",
    "If-Match",
]

CONTRACT_EXPOSED_HEADERS = [
    "X-Request-Id",
    "Retry-After",
    "Idempotent-Replayed",
]


class RequestIdMiddleware:
    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        incoming_request_id: str | None = None
        for header_name, header_value in scope.get("headers", []):
            if header_name.lower() == b"x-request-id":
                decoded = header_value.decode("latin-1").strip()
                if decoded:
                    incoming_request_id = decoded
                break

        request_id = incoming_request_id or new_request_id()
        scope.setdefault("state", {})["request_id"] = request_id

        req_token = set_request_id(request_id)
        org_token = set_org_id(None)
        user_token = set_user_id(None)

        status_code = 500
        start = time.perf_counter()

        async def send_with_request_id(message: Message) -> None:
            nonlocal status_code
            if message["type"] == "http.response.start":
                status_code = int(message["status"])
                headers = list(message.get("headers", []))
                has_request_id = any(k.lower() == b"x-request-id" for k, _ in headers)
                if not has_request_id:
                    headers.append((b"x-request-id", request_id.encode("latin-1")))
                message["headers"] = headers
            await send(message)

        try:
            await self.app(scope, receive, send_with_request_id)
        finally:
            duration_ms = round((time.perf_counter() - start) * 1000, 2)
            logger.info(
                "HTTP request completed",
                extra={
                    "method": scope.get("method"),
                    "path": scope.get("path"),
                    "status_code": status_code,
                    "duration_ms": duration_ms,
                },
            )
            reset_user_id(user_token)
            reset_org_id(org_token)
            reset_request_id(req_token)


def create_app(
    settings: Settings | None = None,
    *,
    clock: Clock | None = None,
    db_engines: DatabaseEngines | None = None,
) -> FastAPI:
    resolved_settings = settings or get_settings()
    configure_logging(resolved_settings.log_level)

    owns_engines = db_engines is None

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        if owns_engines and getattr(app.state, "db_engines", None) is None:
            app.state.db_engines = DatabaseEngines.from_settings(resolved_settings)
        try:
            yield
        finally:
            if owns_engines and getattr(app.state, "db_engines", None) is not None:
                await app.state.db_engines.dispose()
                app.state.db_engines = None

    app = FastAPI(
        title="Vértice Flow API",
        version="0.1.0",
        lifespan=lifespan,
    )

    app.state.settings = resolved_settings
    app.state.clock = clock or SystemClock()
    app.state.db_engines = db_engines

    app.add_middleware(
        CORSMiddleware,
        allow_origins=resolved_settings.frontend_origins,
        allow_credentials=True,
        allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
        allow_headers=CONTRACT_ALLOWED_HEADERS,
        expose_headers=CONTRACT_EXPOSED_HEADERS,
    )
    app.add_middleware(RequestIdMiddleware)

    register_exception_handlers(app)
    app.include_router(health_router)

    return app
