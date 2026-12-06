"""Builds the graph: which nodes exist and how they are connected."""

from langgraph.graph import END, START, StateGraph

from app.agents import job_intel, profile, scorer, supervisor
from app.state import GraphState

WORKERS = {
    "profile_agent": profile.run,
    "job_agent": job_intel.run,
    "scorer": scorer.run,
}


def build_graph(checkpointer=None):
    builder = StateGraph(GraphState)
    builder.add_node("supervisor", supervisor.run)
    for name, fn in WORKERS.items():
        builder.add_node(name, fn)
        builder.add_edge(name, "supervisor")
    builder.add_edge(START, "supervisor")
    builder.add_conditional_edges("supervisor", supervisor.route, [*WORKERS, END])
    return builder.compile(checkpointer=checkpointer)
