
from app.schemas.lead import LeadInput
from app.agents.lead_agent import LeadAgent
from app.tools.scoring import LeadScoringService

lead = LeadInput(
    lead_id="TEST-001",
    name="John Smith",
    company="ABC Technologies",
    email="john@example.com",
    source="Website",
    company_size="201-500",
    industry="Technology",
    budget_usd=5000,
    timeline="Within 30 days",
    decision_role="Decision maker",
    message=(
        "We need an AI chatbot for customer support. "
        "Our budget is $5000 and we want to launch "
        "within 30 days."
    )
)

agent = LeadAgent()

analysis = agent.analyze(lead)

scoring = LeadScoringService()

result = scoring.calculate(lead, analysis)

print("\nANALYSIS")
print(analysis.model_dump_json(indent=2))

print("\nFINAL SCORE")
print(result.model_dump_json(indent=2))