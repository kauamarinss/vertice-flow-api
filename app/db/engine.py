from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import Settings


def create_engine_for_url(database_url: str, *, echo: bool = False) -> AsyncEngine:
    return create_async_engine(
        database_url,
        echo=echo,
        pool_pre_ping=True,
    )


@dataclass(slots=True)
class DatabaseEngines:
    app_engine: AsyncEngine
    platform_engine: AsyncEngine
    app_session_factory: async_sessionmaker[AsyncSession]
    platform_session_factory: async_sessionmaker[AsyncSession]

    @classmethod
    def from_settings(cls, settings: Settings) -> DatabaseEngines:
        app_engine = create_engine_for_url(settings.database_url_app)
        platform_engine = create_engine_for_url(settings.database_url_platform)
        return cls(
            app_engine=app_engine,
            platform_engine=platform_engine,
            app_session_factory=async_sessionmaker(
                app_engine,
                class_=AsyncSession,
                expire_on_commit=False,
                autoflush=False,
            ),
            platform_session_factory=async_sessionmaker(
                platform_engine,
                class_=AsyncSession,
                expire_on_commit=False,
                autoflush=False,
            ),
        )

    async def dispose(self) -> None:
        await self.app_engine.dispose()
        await self.platform_engine.dispose()
