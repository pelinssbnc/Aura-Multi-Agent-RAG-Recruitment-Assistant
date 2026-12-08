from __future__ import annotations

from app.core.logger import logger

from app.agents.matching_agent import analyze_match

from app.services.json_parser import parse_matching_response

from app.validation.hallucination_guard import HallucinationGuard

from app.evaluation.score_engine import ScoreEngine
from app.decision.decision_engine import DecisionEngine
from app.interview.question_generator import (
    InterviewQuestionGenerator,
)
from app.confidence.confidence_engine import (
    ConfidenceEngine,
)


class RecruitmentPipeline:
    """
    Recruitment analysis pipeline.

    Executes all recruitment stages
    in the correct order.
    """

    def run(self):
        logger.info("Recruitment Pipeline started.")

        # 1. Matching Agent (LLM Analysis)
        raw_response = analyze_match()

        # 2. Parse JSON -> MatchingResult
        report = parse_matching_response(raw_response)

        # 3. Validate LLM Output
        report = HallucinationGuard.validate(report)

        # 4. Calculate Deterministic Score
        report.overall_score = ScoreEngine.calculate_score(
            report
        )

        # 5. Generate Hiring Decision
        report.recommendation = DecisionEngine.evaluate(
            report
        )

        # 6. Generate Interview Questions
        report.interview_questions = (
            InterviewQuestionGenerator.generate(
                report
            )
        )

        # 7. Calculate Confidence Score
        report.confidence_score = (
            ConfidenceEngine.calculate(
                report
            )
        )

        logger.info(
            "Recruitment Pipeline completed successfully."
        )

        return report