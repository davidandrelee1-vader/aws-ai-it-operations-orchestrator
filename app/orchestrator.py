from langgraph.graph import StateGraph, START, END

from app.state import IncidentState
from agents.research import research_agent
from agents.diagnostics import diagnostics_agent
from agents.resolution import resolution_agent
from agents.validation import validation_agent


def route_validation(state: IncidentState):

    if state.get("approved", False):
        return "finish"

    if state.get("retry_count", 0) >= 3:
        print("[Orchestrator] Human review required")
        return "finish"

    print("[Orchestrator] Revising resolution")

    return "revise"


def build_workflow():

    workflow = StateGraph(IncidentState)

    workflow.add_node("research", research_agent)
    workflow.add_node("diagnostics", diagnostics_agent)
    workflow.add_node("resolution", resolution_agent)
    workflow.add_node("validation", validation_agent)

    workflow.add_edge(START, "research")
    workflow.add_edge("research", "diagnostics")
    workflow.add_edge("diagnostics", "resolution")
    workflow.add_edge("resolution", "validation")

    workflow.add_conditional_edges(
        "validation",
        route_validation,
        {
            "finish": END,
            "revise": "resolution"
        }
    )

    return workflow.compile()


orchestrator = build_workflow()