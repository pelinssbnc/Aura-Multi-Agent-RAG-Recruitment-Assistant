class RecruitmentPipelineError(Exception):
    """
    Base exception for the recruitment pipeline.
    """

    pass


class JsonParsingError(RecruitmentPipelineError):
    """
    Raised when the LLM response cannot be parsed.
    """

    pass


class ScoreCalculationError(RecruitmentPipelineError):
    """
    Raised when score calculation fails.
    """

    pass


class DecisionEngineError(RecruitmentPipelineError):
    """
    Raised when the hiring decision cannot be produced.
    """

    pass


class HallucinationValidationError(
    RecruitmentPipelineError
):
    """
    Raised when hallucination validation fails.
    """

    pass


class InterviewGenerationError(
    RecruitmentPipelineError
):
    """
    Raised when interview question generation fails.
    """

    pass


class ConfidenceCalculationError(
    RecruitmentPipelineError
):
    """
    Raised when confidence score calculation fails.
    """

    pass