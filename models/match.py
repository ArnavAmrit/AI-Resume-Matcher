from pydantic import BaseModel, Field

class MatchResult(BaseModel):
    candidate_name: str | None = None
    score: float = Field(ge=0, le=100)

    matching_skills: list[str] = Field(default_factory=list)

    missing_required_skills: list[str] = Field(default_factory=list)
    missing_preferred_skills: list[str] = Field(default_factory=list)

    experience_requirement_met: bool | None = None
    education_requirement_met: bool | None = None

    verdict: str
