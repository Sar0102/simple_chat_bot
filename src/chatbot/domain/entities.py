"""Domain entities — pure data, no infrastructure dependencies."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import UUID, uuid4

from chatbot.domain.value_objects import MessageRole


@dataclass
class Message:
    conversation_id: UUID
    role: MessageRole
    content: str
    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class Conversation:
    id: UUID = field(default_factory=uuid4)
    messages: list[Message] = field(default_factory=list)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


@dataclass
class SemanticMemory:
    content: str
    id: UUID = field(default_factory=uuid4)
    embedding: list[float] = field(default_factory=list)
    metadata: dict[str, str] = field(default_factory=dict)
    score: float | None = None
