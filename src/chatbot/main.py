"""FastAPI application entry point."""

from __future__ import annotations

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from chatbot.api.router import router
from chatbot.infrastructure.persistence.database import engine
from chatbot.infrastructure.persistence.models import Base


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncGenerator[None, None]:
    # Create tables on startup (dev convenience; use Alembic in production).
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield
    await engine.dispose()


app = FastAPI(
    title="Chatbot API",
    version="0.1.0",
    lifespan=lifespan,
)
app.include_router(router)
