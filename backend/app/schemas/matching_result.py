from pydantic import BaseModel, Field


class MatchingResult(BaseModel):
    """
    Standard response model for the recruitment analysis pipeline.
    """

    # Category Scores
    technical_score: int = Field(default=0)
    experience_score: int = Field(default=0)
    education_score: int = Field(default=0)
    project_score: int = Field(default=0)
    soft_skill_score: int = Field(default=0)
    language_score: int = Field(default=0)

    # Final Scores
    overall_score: int = Field(default=0)
    confidence_score: int = Field(default=0)

    # Skill Analysis
    matched_skills: list[str] = Field(default_factory=list)
    missing_skills: list[str] = Field(default_factory=list)

    # Experience Analysis
    matched_projects: list[str] = Field(default_factory=list)
    matched_experience: list[str] = Field(default_factory=list)
    matched_certifications: list[str] = Field(default_factory=list)

    # Strengths & Weaknesses
    strengths: list[str] = Field(default_factory=list)
    weaknesses: list[str] = Field(default_factory=list)
    improvements: list[str] = Field(default_factory=list)
    risks: list[str] = Field(default_factory=list)

    # Interview Preparation
    interview_focus: list[str] = Field(default_factory=list)
    interview_questions: list[str] = Field(default_factory=list)

    # Final Recommendation
    recommendation: str = Field(default="")

    # Summary
    summary: str = Field(default="")