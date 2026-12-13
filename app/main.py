import asyncio
import sys

from fastapi import FastAPI

from app.config import settings
from app.routers.generate import router as generate_router
from app.routers.health import router as health_router
from app.routers.research import router as research_router

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

app = FastAPI(title=settings.app_name)
app.include_router(health_router)
app.include_router(generate_router)
app.include_router(research_router)
