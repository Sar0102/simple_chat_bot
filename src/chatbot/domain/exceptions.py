"""Domain exceptions — typed errors for the business layer."""


class DomainError(Exception):
    """Base domain error."""


class ConversationNotFoundError(DomainError):
    def __init__(self, conversation_id: str) -> None:
        super().__init__(f"Conversation {conversation_id} not found")


class LLMError(DomainError):
    """LLM invocation failed."""


class VectorStoreError(DomainError):
    """Vector store operation failed."""
