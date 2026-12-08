from pydantic import BaseModel, Field

from app.schemas.matching_result import MatchingResult


class MatchResponse(BaseModel):
    """
    API response model for recruitment analysis.
    """

    report: MatchingResult
    analysis_mode: str = "cloud"
    duration_ms: float | None = Field(
        default=None,
        description="Analiz süresi (milisaniye)",
    )


class HealthResponse(BaseModel):
    status: str
    project: str
    version: str
    analysis_mode: str
    cloud_llm_available: bool
    tagline: str = "Sadece işinizi değil, auranızı da match'liyorsunuz."
    features: list[str] = Field(default_factory=list)
    docs: dict[str, str] = Field(default_factory=dict)