"""LangGraph agent state definition."""

from __future__ import annotations

from typing import Annotated, TypedDict
from uuid import UUID

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """State for the ReAct agent graph.

    `messages` uses the LangGraph `add_messages` reducer so each node
    appends rather than overwrites the message list.
    """

    messages: Annotated[list[BaseMessage], add_messages]
    conversation_id: UUID
    sources: list[str]
