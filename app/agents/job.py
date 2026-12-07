
def create_initial_state(lead):

    return {
        "lead": lead.model_dump(mode="json"),
        "analysis": None,
        "final_score": None,
        "status": "pending",
        "errors": [],
        "retry_count": 0,
        "review_required": False,
        "human_decision": None
    }
    
