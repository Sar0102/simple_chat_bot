"""FastAPI dependency injection wiring."""

from __future__ import annotations

from collections.abc import AsyncGenerator

from qdrant_client import AsyncQdrantClient
from sqlalchemy.ext.asyncio import AsyncSession

from chatbot.application.use_cases import SendMessageUseCase
from chatbot.config import settings
from chatbot.infrastructure.llm.factory import LLMFactory
from chatbot.infrastructure.persistence.pg_repository import PostgresChatHistoryRepository
from chatbot.infrastructure.vector.qdrant_repository import QdrantSemanticMemoryRepository


async def get_qdrant_client() -> AsyncGenerator[AsyncQdrantClient, None]:
    client = AsyncQdrantClient(url=settings.qdrant_url)
    try:
        yield client
    finally:
        await client.close()


async def get_send_message_use_case(
    session: AsyncSession,
    qdrant: AsyncQdrantClient,
) -> SendMessageUseCase:
    history_repo = PostgresChatHistoryRepository(session)
    memory_repo = QdrantSemanticMemoryRepository(qdrant)
    llm = LLMFactory.create(provider=settings.llm_provider, model=settings.llm_model)
    return SendMessageUseCase(history_repo=history_repo, memory_repo=memory_repo, llm=llm)
