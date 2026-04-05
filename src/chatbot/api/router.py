"""Chat API router."""

from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends
from qdrant_client import AsyncQdrantClient
from sqlalchemy.ext.asyncio import AsyncSession

from chatbot.api.dependencies import get_qdrant_client, get_send_message_use_case
from chatbot.application.dto import ChatRequest, ChatResponse
from chatbot.infrastructure.persistence.database import get_db_session

router = APIRouter(prefix="/chat", tags=["chat"])

DbSession = Annotated[AsyncSession, Depends(get_db_session)]
QdrantClient = Annotated[AsyncQdrantClient, Depends(get_qdrant_client)]


@router.post("", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    session: DbSession,
    qdrant: QdrantClient,
) -> ChatResponse:
    use_case = await get_send_message_use_case(session, qdrant)
    return await use_case.execute(request)
