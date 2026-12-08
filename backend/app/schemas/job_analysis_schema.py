from pydantic import BaseModel


class JobAnalysis(BaseModel):
    required_skills: list[str]
    preferred_skills: list[str]
    soft_skills: list[str]
    experience_level: str
    education: str
    responsibilities: list[str]