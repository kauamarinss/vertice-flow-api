from __future__ import annotations

import logging
from typing import Annotated

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_app_session
from app.core.errors import ApiError
from app.db.session import check_database_ready

logger = logging.getLogger(__name__)

router = APIRouter(tags=["Health"])


class HealthResponse(BaseModel):
    status: str


class ReadinessResponse(BaseModel):
    status: str
    database: str


@router.get("/healthz", response_model=HealthResponse)
async def healthz() -> HealthResponse:
    return HealthResponse(status="ok")


@router.get("/readyz", response_model=ReadinessResponse)
async def readyz(
    session: Annotated[AsyncSession, Depends(get_app_session)],
) -> ReadinessResponse:
    try:
        ready = await check_database_ready(session)
    except (SQLAlchemyError, OSError) as exc:
        logger.warning("Readiness check falhou ao consultar o banco", exc_info=exc)
        raise ApiError(
            code="SERVICE_UNAVAILABLE",
            status=503,
            message="Banco de dados indisponível.",
        ) from exc

    if not ready:
        raise ApiError(
            code="SERVICE_UNAVAILABLE",
            status=503,
            message="Banco de dados indisponível.",
        )
    return ReadinessResponse(status="ready", database="ok")
