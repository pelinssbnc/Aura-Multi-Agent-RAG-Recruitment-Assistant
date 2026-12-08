from __future__ import annotations

from app.core.logger import logger
from app.core.settings import ConfidenceConfig

from app.schemas.matching_result import MatchingResult

from app.exceptions.custom_exceptions import (
    ConfidenceCalculationError,
)


class ConfidenceEngine:
    """
    Calculates confidence score for the recruitment analysis.
    """

    @classmethod
    def calculate(
        cls,
        report: MatchingResult,
    ) -> int:
        """
        Calculates the confidence score for the analysis.
        """

        logger.info("Calculating confidence score.")

        try:

            confidence = ConfidenceConfig.INITIAL_SCORE

            # Missing skills penalty
            confidence -= (
                len(report.missing_skills)
                * ConfidenceConfig.MISSING_SKILL_PENALTY
            )

            # Risk penalty
            confidence -= (
                len(report.risks)
                * ConfidenceConfig.RISK_PENALTY
            )

            # Short summary penalty
            if (
                len(report.summary)
                < ConfidenceConfig.SHORT_SUMMARY_THRESHOLD
            ):
                confidence -= (
                    ConfidenceConfig.SHORT_SUMMARY_PENALTY
                )

            # No matched skills penalty
            if not report.matched_skills:
                confidence -= (
                    ConfidenceConfig.NO_MATCHED_SKILL_PENALTY
                )

            confidence = max(
                0,
                min(confidence, 100),
            )

            logger.info(
                f"Confidence score: {confidence}"
            )

            return confidence

        except Exception as exc:

            logger.exception(
                "Confidence calculation failed."
            )

            raise ConfidenceCalculationError(
                "Failed to calculate confidence score."
            ) from exc