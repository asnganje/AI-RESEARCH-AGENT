
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import asyncio

from sqlalchemy import text

from app.database import engine


async def main() -> None:
    async with engine.connect() as connection:
        selected = await connection.scalar(text("SELECT 1"))
        role = await connection.scalar(text("SELECT current_user"))
        database = await connection.scalar(text("SELECT current_database()"))

        print({
            "selected": selected,
            "role": role,
            "database": database
        })


asyncio.run(main())
