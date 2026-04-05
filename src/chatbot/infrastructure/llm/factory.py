"""LLM factory — Open/Closed Principle for provider selection."""

from __future__ import annotations

from chatbot.domain.ports import LLMPort
from chatbot.infrastructure.llm.openai_adapter import OpenAILLMAdapter

_PROVIDERS: dict[str, type[LLMPort]] = {
    "openai": OpenAILLMAdapter,
}


class LLMFactory:
    @staticmethod
    def create(provider: str = "openai", **kwargs) -> LLMPort:  # noqa: ANN003
        adapter_cls = _PROVIDERS.get(provider)
        if adapter_cls is None:
            msg = f"Unknown LLM provider: {provider}. Available: {list(_PROVIDERS)}"
            raise ValueError(msg)
        return adapter_cls(**kwargs)
