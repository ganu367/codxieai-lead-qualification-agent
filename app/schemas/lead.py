from pydantic import BaseModel,Field,EmailStr,ConfigDict
from typing import Optional


class LeadInput(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True
    )

    lead_id: str
    name: str
    company: str

    email: EmailStr

    phone: Optional[str] = None
    source: str
    company_size: Optional[str] = None
    industry: Optional[str] = None

    budget_usd: Optional[float] = None
    timeline: Optional[str] = None
    decision_role: Optional[str] = None

    message: str
    
    
    