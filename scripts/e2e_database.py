"""Semilla reproducible exclusivamente para la base descartable ecologistica_e2e."""

import asyncio
import os
from urllib.parse import urlsplit, urlunsplit

import asyncpg
from sqlalchemy import text

from app.core.database import engine
from app.db.init_db import init_database


async def main() -> None:
    url = os.environ.get("DATABASE_URL", "")
    parts = urlsplit(url)
    if parts.path != "/ecologistica_e2e" or os.environ.get("ECOLOGISTICA_TEST_DISPOSABLE") != "1":
        raise RuntimeError("E2E requiere la base ecologistica_e2e y autorización de entorno descartable.")
    connection = await asyncpg.connect(urlunsplit(("postgresql", parts.netloc, "/postgres", "", "")))
    try:
        if not await connection.fetchval("SELECT 1 FROM pg_database WHERE datname=$1", "ecologistica_e2e"):
            await connection.execute("CREATE DATABASE ecologistica_e2e")
    finally:
        await connection.close()
    await init_database()
    async with engine.begin() as conn:
        # Identificadores obtenidos del catálogo de esta base aislada, entrecomillados.
        names = await conn.scalars(text("SELECT tablename FROM pg_tables WHERE schemaname='public' AND tablename NOT IN ('spatial_ref_sys','schema_migrations')"))
        tables = ",".join('"' + name.replace('"', '""') + '"' for name in names)
        if tables:
            await conn.execute(text(f"TRUNCATE TABLE {tables} RESTART IDENTITY CASCADE"))
    await init_database()
    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(main())
