"""Domain ports — abstract interfaces that infrastructure must implement."""

from __future__ import annotations

from abc import ABC, abstractmethod
from uuid import UUID

from chatbot.domain.entities import Message, SemanticMemory


class ChatHistoryRepository(ABC):
    @abstractmethod
    async def save_message(self, message: Message) -> None: ...

    @abstractmethod
    async def get_history(self, conversation_id: UUID, limit: int = 20) -> list[Message]: ...


class SemanticMemoryRepository(ABC):
    @abstractmethod
    async def search(self, query: str, top_k: int = 5) -> list[SemanticMemory]: ...

    @abstractmethod
    async def store(self, content: str, metadata: dict[str, str] | None = None) -> None: ...


class LLMPort(ABC):
    @abstractmethod
    async def ainvoke(self, messages: list[dict[str, str]]) -> str: ...
