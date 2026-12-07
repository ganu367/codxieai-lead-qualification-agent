from app.schemas.lead import LeadInput
from app.agents.lead_agent import LeadAgent
from app.tools.scoring import LeadScoringService
from app.schemas.analysis import LeadAnalysis
from langgraph.types import interrupt
from app.tools.audit import AuditLogger
from app.tools.export import LeadExportService

lead_agent = LeadAgent()
lead_scoring_service = LeadScoringService()
audit_logger = AuditLogger()
export_service = LeadExportService()

def analyze_lead(state):

    print("Analyzing lead...")

    lead = LeadInput.model_validate(state["lead"])

    analysis = lead_agent.analyze(lead)

    return {
        "analysis": analysis.model_dump(),
        "status": "analyzed"
    }
    
def calculate_score(state):

    print("Calculating lead score...")

    lead = LeadInput.model_validate(state["lead"])
    analysis = LeadAnalysis.model_validate(state["analysis"])

    result = lead_scoring_service.calculate(
        lead=lead,
        analysis=analysis
    )

    return {
        "final_score": result.model_dump(),
        "status": "scored"
    }


def validate_result(state):

    print("Validating result...")

    result = state["final_score"]

    errors = []

    if not 1 <= result["score"] <= 5:
        errors.append("Invalid lead score")

    if not result.get("category"):
        errors.append("Missing lead category")

    if not result.get("reason"):
        errors.append("Missing scoring reason")

    review_required = (
        result["score"] < 2.5
        or bool(state["analysis"].get("missing_information"))
        or bool(errors)
    )

    return {
        "errors": errors,
        "review_required": review_required,
        "status": "review_required" if review_required else "validated"
    }
    
# def human_review(state):

#     decision = interrupt({
#         "message": "Lead requires human approval",
#         "lead": state["lead"],
#         "analysis": state["analysis"],
#         "score": state["final_score"],
#         "options": ["approved", "reject"]
#     })

#     return {
#         "human_decision": decision,
#         "status": decision
#     }
def human_review(state):

    print("Lead requires human review.")

    decision = interrupt({
        "message": "Lead requires human approval",
        "lead": state["lead"],
        "analysis": state["analysis"],
        "score": state["final_score"],
        "options": ["approved", "reject"]
    })

    return {
        "human_decision": decision,
        "status": decision["action"]
    }
    
def log_decision(state):

    print("Recording audit event...")

    decision = state.get("human_decision") or {}

    audit_logger.log_event(
        event_type="lead_decision",
        lead_id=state["lead"]["lead_id"],
        details={
            "category": state["final_score"]["category"],
            "score": state["final_score"]["score"],
            "priority": state["final_score"]["priority"],
            "status": state["status"],
            "reviewed_by": decision.get("reviewed_by"),
            "comment": decision.get("comment"),
            "export_ready": state.get("export_ready", False)
        }
    )

    return {
        "audit_logged": True
    }


 
def validate_human_decision(state):

    decision = state.get("human_decision")

    if not isinstance(decision, dict):
        raise ValueError("Invalid human decision")

    action = decision.get("action")
    print(action)
    if action not in ["approved", "reject"]:
        raise ValueError("Decision must be approve or reject")

    return {
        "status": f"human_{action}"
    }
 
# def export_approved_lead(state):

#     print("Exporting approved lead...")

#     record = export_service.export_lead(state)

#     return {
#         "status": "approved",
#         "export_ready": True,
#         "exported_record": record
#     }


    
def export_approved_lead(state):
    print("Preparing approved lead for export...")

    decision = state.get("human_decision") or {}
    print(f'After reviewed human action is {decision}')
    if decision.get("action") != "approved":
        raise ValueError("Only approved leads can be exported")

    record = export_service.export_lead(state)
    print(record)
    return {
        "status": "approved",
        "export_ready": True,
        "exported_record": record
    }
def reject_lead(state):

    print("Lead rejected by human reviewer.")

    return {
        "status": "rejected",
        "export_ready": False
    }