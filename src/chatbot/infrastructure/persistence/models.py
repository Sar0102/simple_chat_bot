"""SQLAlchemy ORM table definitions (classical mapping)."""

from __future__ import annotations

import uuid

from sqlalchemy import Column, DateTime, String, Text, Uuid, func
from sqlalchemy.orm import registry

mapper_registry = registry()
Base = mapper_registry.generate_base()


class ConversationModel(Base):
    __tablename__ = "conversations"

    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)


class MessageModel(Base):
    __tablename__ = "messages"

    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    conversation_id = Column(Uuid, nullable=False, index=True)
    role = Column(String(16), nullable=False)
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
