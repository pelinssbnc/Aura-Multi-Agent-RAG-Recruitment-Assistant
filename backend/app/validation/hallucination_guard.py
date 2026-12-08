from __future__ import annotations

from app.core.logger import logger
from app.core.settings import HallucinationConfig
from app.schemas.matching_result import MatchingResult

from app.exceptions.custom_exceptions import (
    HallucinationValidationError,
)


class HallucinationGuard:
    """
    Validates and sanitizes LLM output before
    downstream processing.
    """

    @classmethod
    def validate(
        cls,
        report: MatchingResult,
    ) -> MatchingResult:
        """
        Cleans and validates the generated report.
        """

        logger.info("Running Hallucination Guard.")

        try:

            report.matched_skills = cls._clean(
                report.matched_skills
            )

            report.missing_skills = cls._clean(
                report.missing_skills
            )

            report.matched_projects = cls._clean(
                report.matched_projects
            )

            report.matched_experience = cls._clean(
                report.matched_experience
            )

            report.matched_certifications = cls._clean(
                report.matched_certifications
            )

            report.strengths = cls._clean(
                report.strengths
            )

            report.weaknesses = cls._clean(
                report.weaknesses
            )

            report.improvements = cls._clean(
                report.improvements
            )

            report.risks = cls._clean(
                report.risks
            )

            report.interview_focus = cls._clean(
                report.interview_focus
            )

            report.interview_questions = cls._clean(
                report.interview_questions
            )

            report.summary = report.summary.strip()

            logger.info(
                "Hallucination Guard completed successfully."
            )

            return report

        except Exception as exc:

            logger.exception(
                "Hallucination Guard failed."
            )

            raise HallucinationValidationError(
                "Failed to validate LLM output."
            ) from exc

    @classmethod
    def _clean(
        cls,
        values: list[str] | None,
    ) -> list[str]:
        """
        Removes duplicate, empty and invalid values.
        Limits the maximum list size.
        """

        if not values:
            return []

        cleaned: list[str] = []
        seen: set[str] = set()

        for value in values:

            if not isinstance(value, str):
                continue

            value = value.strip()

            if not value:
                continue

            normalized = value.lower()

            if normalized in seen:
                continue

            seen.add(normalized)

            cleaned.append(value)

        logger.debug(
            f"Cleaned list size: {len(cleaned)}"
        )

        return cleaned[
            : HallucinationConfig.MAX_LIST_ITEMS
        ]