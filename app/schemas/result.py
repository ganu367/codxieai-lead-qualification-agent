from pydantic import BaseModel, Field
from typing import Literal

class LeadScore(BaseModel):
    lead_id: str
    category: Literal[
        "Hot Lead",
        "Warm Lead",
        "Cold Lead",
        "Not Relevant"
    ]
    score: float = Field(
        ge=1,
        le=5
    )
    priority: Literal[
        "High",
        "Medium",
        "Low"
    ]
    reason: str
    review_required: bool = False