"""PostgreSQL implementation of ChatHistoryRepository."""

from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from chatbot.domain.entities import Message
from chatbot.domain.ports import ChatHistoryRepository
from chatbot.infrastructure.persistence.mappers import MessageMapper
from chatbot.infrastructure.persistence.models import ConversationModel, MessageModel


class PostgresChatHistoryRepository(ChatHistoryRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save_message(self, message: Message) -> None:
        # Idempotent conversation creation via merge.
        conv = ConversationModel(id=message.conversation_id)
        await self._session.merge(conv)

        row = MessageModel(**MessageMapper.to_dict(message))
        self._session.add(row)
        await self._session.commit()

    async def get_history(self, conversation_id: UUID, limit: int = 20) -> list[Message]:
        stmt = (
            select(MessageModel)
            .where(MessageModel.conversation_id == conversation_id)
            .order_by(MessageModel.created_at.desc())
            .limit(limit)
        )
        result = await self._session.execute(stmt)
        rows = result.scalars().all()
        return [MessageMapper.to_domain(r) for r in reversed(rows)]
