"""Mappers between ORM rows and domain entities."""

from __future__ import annotations

from chatbot.domain.entities import Message
from chatbot.domain.value_objects import MessageRole
from chatbot.infrastructure.persistence.models import MessageModel


class MessageMapper:
    @staticmethod
    def to_domain(row: MessageModel) -> Message:
        return Message(
            id=row.id,
            conversation_id=row.conversation_id,
            role=MessageRole(row.role),
            content=row.content,
            created_at=row.created_at,
        )

    @staticmethod
    def to_dict(entity: Message) -> dict:
        return {
            "id": entity.id,
            "conversation_id": entity.conversation_id,
            "role": entity.role.value,
            "content": entity.content,
            "created_at": entity.created_at,
        }
