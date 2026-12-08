from pydantic import BaseModel, Field


class MatchAnalysis(BaseModel):
    overall_score: int = Field(
        description="Candidate compatibility score between 0 and 100."
    )

    matched_skills: list[str]

    missing_skills: list[str]

    strengths: list[str]

    improvements: list[str]

    recommendation: str

    summary: str