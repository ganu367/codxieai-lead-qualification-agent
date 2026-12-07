def route_after_validation(state):

    if state["errors"]:
        return "review"

    if state["review_required"]:
        return "review"

    return "complete"

def route_after_human_review(state):

    if state["human_decision"]["action"] == "approved":
        return "approved"

    return "reject"