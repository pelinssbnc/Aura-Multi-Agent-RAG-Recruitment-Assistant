from pydantic import BaseModel


class MatchingReport(BaseModel):
    overall_score: int
    matched_skills: list[str]
    missing_skills: list[str]
    strengths: list[str]
    recommendations: list[str]