"""Application use cases — orchestrate domain objects and ports."""

from __future__ import annotations

from uuid import uuid4

from langchain_core.messages import HumanMessage, SystemMessage

from chatbot.application.agent.graph import build_agent_graph
from chatbot.application.agent.tools import bind_repositories
from chatbot.application.dto import ChatRequest, ChatResponse
from chatbot.domain.entities import Message
from chatbot.domain.ports import ChatHistoryRepository, LLMPort, SemanticMemoryRepository
from chatbot.domain.value_objects import MessageRole

SYSTEM_PROMPT = (
    "You are a helpful assistant. Use the available tools to retrieve "
    "chat history and search semantic memory when needed. Always ground "
    "your answers in the retrieved context."
)


class SendMessageUseCase:
    def __init__(
        self,
        history_repo: ChatHistoryRepository,
        memory_repo: SemanticMemoryRepository,
        llm: LLMPort,
    ) -> None:
        self._history = history_repo
        self._memory = memory_repo
        self._llm = llm

    async def execute(self, request: ChatRequest) -> ChatResponse:
        conversation_id = request.conversation_id or uuid4()

        # Persist the user message.
        user_msg = Message(
            conversation_id=conversation_id,
            role=MessageRole.USER,
            content=request.message,
        )
        await self._history.save_message(user_msg)

        # Inject repos into tools and build graph.
        bind_repositories(self._history, self._memory)
        graph = build_agent_graph(self._llm)  # type: ignore[arg-type]

        # Run the ReAct loop.
        result = await graph.ainvoke(
            {
                "messages": [
                    SystemMessage(content=SYSTEM_PROMPT),
                    HumanMessage(content=request.message),
                ],
                "conversation_id": conversation_id,
                "sources": [],
            },
        )

        reply_text = result["messages"][-1].content
        sources: list[str] = result.get("sources", [])

        # Persist the assistant reply.
        assistant_msg = Message(
            conversation_id=conversation_id,
            role=MessageRole.ASSISTANT,
            content=reply_text,
        )
        await self._history.save_message(assistant_msg)

        return ChatResponse(
            conversation_id=conversation_id,
            reply=reply_text,
            sources=sources,
        )
