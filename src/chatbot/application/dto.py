"""Data Transfer Objects for the API boundary."""

from __future__ import annotations

from uuid import UUID

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    conversation_id: UUID | None = Field(
        default=None,
        description="Existing conversation ID. Omit to start a new conversation.",
    )
    message: str = Field(..., min_length=1, max_length=4096)


class ChatResponse(BaseModel):
    conversation_id: UUID
    reply: str
    sources: list[str] = Field(default_factory=list)
