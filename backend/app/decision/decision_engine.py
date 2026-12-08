from __future__ import annotations

from app.core.logger import logger
from app.core.settings import DecisionConfig
from app.schemas.matching_result import MatchingResult

from app.exceptions.custom_exceptions import (
    DecisionEngineError,
)


class DecisionEngine:
    """
    Rule-based hiring decision engine.

    Produces the final recruitment recommendation
    based on deterministic business rules.
    """

    @classmethod
    def evaluate(
        cls,
        report: MatchingResult,
    ) -> str:
        """
        Evaluates the recruitment result and returns
        the final hiring recommendation.
        """

        logger.info("Evaluating hiring decision.")

        try:

            score = report.overall_score
            technical = report.technical_score
            experience = report.experience_score
            missing = len(report.missing_skills)

            # Strong Hire
            if (
                score >= DecisionConfig.STRONG_HIRE_SCORE
                and technical >= DecisionConfig.STRONG_HIRE_TECHNICAL_SCORE
                and experience >= DecisionConfig.STRONG_HIRE_EXPERIENCE_SCORE
                and missing
                <= DecisionConfig.MAX_STRONG_HIRE_MISSING_SKILLS
            ):
                decision = "Strong Hire"

            # Hire
            elif (
                score >= DecisionConfig.HIRE_SCORE
                and technical >= DecisionConfig.HIRE_TECHNICAL_SCORE
                and missing
                <= DecisionConfig.MAX_HIRE_MISSING_SKILLS
            ):
                decision = "Hire"

            # Interview
            elif score >= DecisionConfig.INTERVIEW_SCORE:
                decision = "Interview"

            # Reject
            else:
                decision = "Reject"

            logger.info(
                f"Hiring decision completed: {decision}"
            )

            return decision

        except Exception as exc:

            logger.exception(
                "Decision Engine failed."
            )

            raise DecisionEngineError(
                "Failed to evaluate hiring decision."
            ) from exc