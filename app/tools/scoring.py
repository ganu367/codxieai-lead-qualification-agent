from app.schemas.result import LeadScore

class LeadScoringService:
    
    WEIGHTS = {
        "budget_rating": 0.30,
        "requirement_rating": 0.25,
        "timeline_rating": 0.20,
        "authority_rating": 0.15,
        "clarity_rating": 0.10
    }
    
    def calculate(self, lead, analysis):

        score = sum(
            getattr(analysis, criterion) * weight
            for criterion, weight in self.WEIGHTS.items()
        )

        score = round(score, 2)

        if analysis.category == "Not Relevant":
            priority = "Low"
        elif score >= 4:
            priority = "High"
        elif score >= 2.5:
            priority = "Medium"
        else:
            priority = "Low"

        return LeadScore(
            lead_id=lead.lead_id,
            category=analysis.category,
            score=score,
            priority=priority,
            reason=analysis.reason,
            review_required=bool(
                analysis.missing_information
            )
        )
        