from dataclasses import dataclass


@dataclass(frozen=True)
class ScoringConfig:
    """
    Weight configuration for recruitment scoring.
    """

    TECHNICAL_WEIGHT: float = 0.35
    EXPERIENCE_WEIGHT: float = 0.25
    PROJECT_WEIGHT: float = 0.15
    EDUCATION_WEIGHT: float = 0.10
    SOFT_SKILL_WEIGHT: float = 0.10
    LANGUAGE_WEIGHT: float = 0.05

    MISSING_SKILL_PENALTY: int = 2
    MATCHED_SKILL_BONUS: int = 1
    MAX_MATCHED_SKILL_BONUS: int = 10


@dataclass(frozen=True)
class DecisionConfig:
    """
    Hiring decision thresholds.
    """

    STRONG_HIRE_SCORE: int = 90
    HIRE_SCORE: int = 80
    INTERVIEW_SCORE: int = 60

    STRONG_HIRE_TECHNICAL_SCORE: int = 90
    STRONG_HIRE_EXPERIENCE_SCORE: int = 80

    HIRE_TECHNICAL_SCORE: int = 75

    MAX_STRONG_HIRE_MISSING_SKILLS: int = 2
    MAX_HIRE_MISSING_SKILLS: int = 4


@dataclass(frozen=True)
class HallucinationConfig:
    """
    Validation settings.
    """

    MAX_LIST_ITEMS: int = 20


@dataclass(frozen=True)
class InterviewConfig:
    """
    Interview generation settings.
    """

    QUESTION_COUNT: int = 5


@dataclass(frozen=True)
class ConfidenceConfig:
    """
    Confidence score settings.
    """

    INITIAL_SCORE: int = 100

    MISSING_SKILL_PENALTY: int = 2
    RISK_PENALTY: int = 3

    SHORT_SUMMARY_THRESHOLD: int = 50
    SHORT_SUMMARY_PENALTY: int = 10

    NO_MATCHED_SKILL_PENALTY: int = 20


@dataclass(frozen=True)
class RetrieverConfig:
    """
    RAG retrieval settings.
    """

    TOP_K: int = 5


@dataclass(frozen=True)
class LLMConfig:
    """
    Default LLM settings.
    """

    TEMPERATURE: float = 0.2