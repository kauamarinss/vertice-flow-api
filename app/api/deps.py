from __future__ import annotations

from collections.abc import AsyncIterator
from typing import cast

from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.clock import Clock
from app.core.config import Settings
from app.db.engine import DatabaseEngines
from app.db.session import open_session


def get_settings_dep(request: Request) -> Settings:
    return cast(Settings, request.app.state.settings)


def get_clock(request: Request) -> Clock:
    return cast(Clock, request.app.state.clock)


def _get_engines(request: Request) -> DatabaseEngines:
    return cast(DatabaseEngines, request.app.state.db_engines)


async def get_app_session(request: Request) -> AsyncIterator[AsyncSession]:
    engines = _get_engines(request)
    async for session in open_session(engines.app_session_factory):
        yield session


async def get_platform_session(request: Request) -> AsyncIterator[AsyncSession]:
    engines = _get_engines(request)
    async for session in open_session(engines.platform_session_factory):
        yield session
