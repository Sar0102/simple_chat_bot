"""LangGraph tools — bridge between the agent and domain repositories."""

from __future__ import annotations

from uuid import UUID

from langchain_core.tools import tool

from chatbot.domain.ports import ChatHistoryRepository, SemanticMemoryRepository

# Module-level holders injected at graph-build time.
_history_repo: ChatHistoryRepository | None = None
_memory_repo: SemanticMemoryRepository | None = None


def bind_repositories(
    history: ChatHistoryRepository,
    memory: SemanticMemoryRepository,
) -> None:
    """Inject repository implementations before the graph is compiled."""
    global _history_repo, _memory_repo  # noqa: PLW0603
    _history_repo = history
    _memory_repo = memory


@tool
async def get_chat_history(conversation_id: str, limit: int = 10) -> str:
    """Retrieve recent chat history for the given conversation."""
    assert _history_repo is not None, "Repositories not bound"
    messages = await _history_repo.get_history(UUID(conversation_id), limit=limit)
    if not messages:
        return "No prior messages found."
    return "\n".join(f"{m.role}: {m.content}" for m in messages)


@tool
async def search_semantic_memory(query: str, top_k: int = 5) -> str:
    """Search the semantic memory store for relevant context."""
    assert _memory_repo is not None, "Repositories not bound"
    results = await _memory_repo.search(query, top_k=top_k)
    if not results:
        return "No relevant memories found."
    return "\n---\n".join(r.content for r in results)
