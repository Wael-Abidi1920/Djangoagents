from langgraph.graph import StateGraph, END
from agents.agentDemo.state import AgentState
from agents.agentDemo.nodes import (
    generate_transformer_node,
    create_file_node,
    rebuild_pipeline_node,
)

_graph_cache = None

def build_graph():
    builder = StateGraph(AgentState)

    builder.add_node("generate", generate_transformer_node)
    builder.add_node("create_file", create_file_node)
    builder.add_node("rebuild", rebuild_pipeline_node)

    builder.set_entry_point("generate")
    builder.add_edge("generate", "create_file")
    builder.add_edge("create_file", "rebuild")
    builder.add_edge("rebuild", END)

    return builder.compile()

class GraphProxy:
    """Lazy-loading proxy for the graph"""
    def __getattr__(self, name):
        global _graph_cache
        if _graph_cache is None:
            _graph_cache = build_graph()
        return getattr(_graph_cache, name)

graph = GraphProxy()
