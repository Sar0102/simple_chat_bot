"""LangGraph ReAct agent graph builder."""

from __future__ import annotations

from typing import TYPE_CHECKING

from langgraph.graph import END, StateGraph
from langgraph.prebuilt import ToolNode

from chatbot.application.agent.state import AgentState
from chatbot.application.agent.tools import get_chat_history, search_semantic_memory

if TYPE_CHECKING:
    from langchain_core.language_models import BaseChatModel
    from langgraph.graph.state import CompiledStateGraph

ALL_TOOLS = [get_chat_history, search_semantic_memory]


def _should_continue(state: AgentState) -> str:
    """Route: if the last message has tool_calls → run tools, else → end."""
    last = state["messages"][-1]
    if hasattr(last, "tool_calls") and last.tool_calls:
        return "tools"
    return END


def build_agent_graph(llm: BaseChatModel) -> CompiledStateGraph:
    """Create the cyclic ReAct graph: agent ↔ tools."""
    model = llm.bind_tools(ALL_TOOLS)

    async def agent_node(state: AgentState) -> dict:
        response = await model.ainvoke(state["messages"])
        return {"messages": [response]}

    graph = StateGraph(AgentState)
    graph.add_node("agent", agent_node)
    graph.add_node("tools", ToolNode(ALL_TOOLS))

    graph.set_entry_point("agent")
    graph.add_conditional_edges("agent", _should_continue, {"tools": "tools", END: END})
    graph.add_edge("tools", "agent")

    return graph.compile()
