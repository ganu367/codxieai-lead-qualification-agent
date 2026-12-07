from typing import TypedDict, Optional

class LeadWorkflowState(TypedDict):

    lead: dict
    analysis: Optional[dict]
    final_score: Optional[dict]

    status: str
    errors: list[str]
    retry_count: int

    review_required: bool
    human_decision: Optional[dict]

    export_ready: bool
    export_ready: bool
    exported_record: Optional[dict]
    audit_logged: bool