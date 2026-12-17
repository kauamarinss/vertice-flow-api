from __future__ import annotations

import os
from collections.abc import AsyncIterator
from datetime import UTC, datetime
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from fastapi import FastAPI
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession

from app.api.deps import get_app_session
from app.core.clock import FrozenClock
from app.core.config import Settings
from app.db.engine import DatabaseEngines, create_engine_for_url
from app.main import create_app

REPO_ROOT = Path(__file__).resolve().parent.parent


def _build_test_settings() -> Settings:
    return Settings(
        env="test",
        database_url_app=os.environ.get(
            "TEST_DATABASE_URL_APP",
            "postgresql+asyncpg://vertice_app:vertice_app_dev@localhost:5433/vertice_test",
        ),
        database_url_platform=os.environ.get(
            "TEST_DATABASE_URL_PLATFORM",
            "postgresql+asyncpg://vertice_platform:vertice_platform_dev@localhost:5433/vertice_test",
        ),
        database_url_migrator=os.environ.get(
            "TEST_DATABASE_URL_MIGRATOR",
            "postgresql+asyncpg://vertice_migrator:vertice_migrator_dev@localhost:5433/vertice_test",
        ),
        frontend_origins=["http://localhost:5173", "http://localhost:3000"],
        frontend_base_url="http://localhost:5173",
        public_api_base_url="http://testserver",
        cookie_secure=False,
        log_level="INFO",
    )


@pytest.fixture(scope="session")
def test_settings() -> Settings:
    return _build_test_settings()


@pytest.fixture(scope="session", autouse=True)
def migrated_test_db(test_settings: Settings) -> None:
    alembic_cfg = Config(str(REPO_ROOT / "alembic.ini"))
    alembic_cfg.set_main_option("script_location", str(REPO_ROOT / "migrations"))
    alembic_cfg.set_main_option("sqlalchemy.url", test_settings.database_url_migrator)
    command.upgrade(alembic_cfg, "head")


@pytest.fixture(scope="session")
async def test_db_engines(
    test_settings: Settings, migrated_test_db: None
) -> AsyncIterator[DatabaseEngines]:
    engines = DatabaseEngines.from_settings(test_settings)
    try:
        yield engines
    finally:
        await engines.dispose()


@pytest.fixture(scope="session")
async def migrator_engine(
    test_settings: Settings, migrated_test_db: None
) -> AsyncIterator[AsyncEngine]:
    engine = create_engine_for_url(test_settings.database_url_migrator)
    try:
        yield engine
    finally:
        await engine.dispose()


@pytest.fixture
async def db_session(test_db_engines: DatabaseEngines) -> AsyncIterator[AsyncSession]:
    async with test_db_engines.app_engine.connect() as connection:
        outer_tx = await connection.begin()
        session = AsyncSession(
            bind=connection,
            expire_on_commit=False,
            autoflush=False,
            join_transaction_mode="create_savepoint",
        )
        try:
            yield session
        finally:
            await session.close()
            if outer_tx.is_active:
                await outer_tx.rollback()


@pytest.fixture
def clock() -> FrozenClock:
    return FrozenClock(datetime(2026, 1, 15, 12, 0, 0, tzinfo=UTC))


@pytest.fixture
def app(
    test_settings: Settings,
    clock: FrozenClock,
    test_db_engines: DatabaseEngines,
    db_session: AsyncSession,
) -> FastAPI:
    application = create_app(
        settings=test_settings,
        clock=clock,
        db_engines=test_db_engines,
    )

    async def _override_app_session() -> AsyncIterator[AsyncSession]:
        yield db_session

    application.dependency_overrides[get_app_session] = _override_app_session
    return application


@pytest.fixture
async def client(app: FastAPI) -> AsyncIterator[AsyncClient]:
    transport = ASGITransport(app=app, raise_app_exceptions=False)
    async with AsyncClient(transport=transport, base_url="http://testserver") as async_client:
        yield async_client
