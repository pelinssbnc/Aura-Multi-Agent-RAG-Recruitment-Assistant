from pydantic import BaseModel


class CVAnalysis(BaseModel):
    technical_skills: list[str]
    soft_skills: list[str]
    experience: list[str]
    education: list[str]
    certifications: list[str]
    strengths: list[str]