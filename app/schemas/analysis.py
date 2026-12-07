from pydantic import BaseModel, Field
from typing import Literal

class LeadAnalysis(BaseModel):
    requirement_summary: str = Field(
        description="Summary of what the lead needs"
    )
    budget_rating: int = Field(
        ge=1, le=5,
        description="Budget suitability rating"
    )
    requirement_rating: int = Field(
        ge=1, le=5
    )
    timeline_rating: int = Field(
        ge=1, le=5
    )

    authority_rating: int = Field(
        ge=1, le=5
    )

    clarity_rating: int = Field(
        ge=1, le=5
    )
    missing_information: list[str] = Field(
        default_factory=list
    )
    category: Literal[
        "Hot Lead",
        "Warm Lead",
        "Cold Lead",
        "Not Relevant"
    ]
    reason: str
    
class ReviewRequest(BaseModel):
    action: Literal["approved", "reject"]
    reviewed_by: str
    comment: str = ""
