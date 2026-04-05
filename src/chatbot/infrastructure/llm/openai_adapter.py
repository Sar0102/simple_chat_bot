"""OpenAI LLM adapter — implements LLMPort with langchain-openai."""

from __future__ import annotations

from langchain_openai import ChatOpenAI

from chatbot.domain.ports import LLMPort


class OpenAILLMAdapter(LLMPort):
    """Wraps ChatOpenAI to satisfy the domain LLMPort interface.

    Also acts as a BaseChatModel (via composition) so it can be passed
    directly to LangGraph's `bind_tools`.
    """

    def __init__(self, model: str = "gpt-4o-mini", temperature: float = 0.3) -> None:
        self._client = ChatOpenAI(model=model, temperature=temperature)

    async def ainvoke(self, messages: list[dict[str, str]]) -> str:
        response = await self._client.ainvoke(messages)
        return str(response.content)

    # Expose the underlying ChatOpenAI for LangGraph tool binding.
    def bind_tools(self, tools: list) -> object:  # noqa: ANN001
        return self._client.bind_tools(tools)

    def __getattr__(self, name: str):  # noqa: ANN204
        """Proxy attribute access to the underlying ChatOpenAI."""
        return getattr(self._client, name)
