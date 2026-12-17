from __future__ import annotations

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession


async def test_database_roles_exist_without_bypassrls(migrator_engine: AsyncEngine) -> None:
    async with migrator_engine.connect() as conn:
        result = await conn.execute(
            text(
                """
                SELECT rolname, rolcanlogin, rolsuper, rolbypassrls
                FROM pg_roles
                WHERE rolname IN ('vertice_migrator', 'vertice_app', 'vertice_platform')
                ORDER BY rolname
                """
            )
        )
        rows = {row.rolname: row for row in result.fetchall()}

    assert set(rows.keys()) == {"vertice_app", "vertice_migrator", "vertice_platform"}

    for role_name in ("vertice_app", "vertice_platform", "vertice_migrator"):
        assert rows[role_name].rolcanlogin is True
        assert rows[role_name].rolsuper is False
        assert rows[role_name].rolbypassrls is False


async def test_db_session_runs_inside_rolled_back_transaction(db_session: AsyncSession) -> None:
    result = await db_session.execute(text("SELECT current_database(), current_user"))
    db_name, db_user = result.one()
    assert db_name == "vertice_test"
    assert db_user == "vertice_app"
