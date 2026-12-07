from app.services.llm_service import LLMService 
from app.schemas.analysis import LeadAnalysis
from app.agents.prompts import lead_analysis_prompt

class LeadAgent:
    def __init__(self):
        self.llm_service = LLMService()
        self.structured_llm = (
            self.llm_service
            .get_structured_llm(LeadAnalysis)
        )
        self.chain = ( lead_analysis_prompt | self.structured_llm)
        
    def analyze(self, lead):
        result = self.chain.invoke({

            "lead_id": lead.lead_id,
            "company": lead.company,
            "industry": lead.industry,
            "budget_usd": lead.budget_usd,
            "timeline": lead.timeline,
            "decision_role": lead.decision_role,
            "message": lead.message

        })
        
        return result