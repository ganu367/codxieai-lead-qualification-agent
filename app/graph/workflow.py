from langgraph.graph import StateGraph, START, END

from app.graph.state import LeadWorkflowState
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from app.tools.export import LeadExportService
export_service = LeadExportService()

from app.graph.nodes import (
    analyze_lead,
    calculate_score,
    validate_result,log_decision,human_review,validate_human_decision,export_approved_lead,reject_lead
)
from app.graph.edges import (
    route_after_validation,route_after_human_review
)



def build_workflow():

    graph = StateGraph(LeadWorkflowState)

    # Register nodes
    graph.add_node("analyze_lead", analyze_lead)
    graph.add_node("calculate_score", calculate_score)
    graph.add_node("validate_result", validate_result)
    graph.add_node("human_review", human_review)
    graph.add_node("validate_human_decision", validate_human_decision)
    graph.add_node("export_approved_lead", export_approved_lead)
    graph.add_node("reject_lead", reject_lead)
    graph.add_node("log_decision", log_decision)

    # Register edges
    graph.add_edge(START, "analyze_lead")

    graph.add_edge("analyze_lead", "calculate_score")

    graph.add_edge("calculate_score", "validate_result")
    
    graph.add_conditional_edges(
    "validate_result",
    route_after_validation,
    {
        "review": "human_review",
        "complete": END
    }
)
    
    graph.add_edge("human_review", "validate_human_decision")


    # Conditional routing
    graph.add_conditional_edges(
    "validate_human_decision",
    route_after_human_review,
    {
        "approved": "export_approved_lead",
        "reject": "reject_lead"
    }
)

    graph.add_edge("export_approved_lead", "log_decision")
    graph.add_edge("reject_lead", "log_decision")
    graph.add_edge("log_decision", END)
    
    checkpointer = InMemorySaver()

    return graph.compile(
    checkpointer=checkpointer
)