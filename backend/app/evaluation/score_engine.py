from __future__ import annotations

from app.core.logger import logger
from app.core.settings import ScoringConfig
from app.schemas.matching_result import MatchingResult

from app.exceptions.custom_exceptions import (
    ScoreCalculationError,
)


class ScoreEngine:
    """
    Calculates a deterministic recruitment score
    based on weighted evaluation criteria.
    """

    @classmethod
    def calculate_score(
        cls,
        report: MatchingResult,
    ) -> int:
        """
        Calculates the final recruitment score.

        Args:
            report: MatchingResult object.

        Returns:
            int: Final score between 0 and 100.
        """

        logger.info("Calculating recruitment score.")

        try:

            weighted_score = (

                report.technical_score * ScoringConfig.TECHNICAL_WEIGHT +

                report.experience_score * ScoringConfig.EXPERIENCE_WEIGHT +

                report.project_score * ScoringConfig.PROJECT_WEIGHT +

                report.education_score * ScoringConfig.EDUCATION_WEIGHT +

                report.soft_skill_score * ScoringConfig.SOFT_SKILL_WEIGHT +

                report.language_score * ScoringConfig.LANGUAGE_WEIGHT

            )

            penalty = (
                len(report.missing_skills)
                * ScoringConfig.MISSING_SKILL_PENALTY
            )

            bonus = min(
                len(report.matched_skills)
                * ScoringConfig.MATCHED_SKILL_BONUS,
                ScoringConfig.MAX_MATCHED_SKILL_BONUS,
            )

            final_score = round(
                weighted_score - penalty + bonus
            )

            final_score = max(
                0,
                min(final_score, 100),
            )

            logger.info(
                f"Final recruitment score: {final_score}"
            )

            return final_score

        except Exception as exc:

            logger.exception(
                "Score calculation failed."
            )

            raise ScoreCalculationError(
                "Failed to calculate recruitment score."
            ) from exc