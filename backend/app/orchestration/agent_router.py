from __future__ import annotations

from app.core.logger import logger
from app.interview.question_generator import InterviewQuestionGenerator

from app.agents.cv_agent import analyze_cv
from app.agents.job_agent import analyze_job
from app.agents.matching_agent import analyze_match

from app.services.json_parser import parse_matching_response

from app.evaluation.score_engine import ScoreEngine
from app.decision.decision_engine import DecisionEngine
from app.confidence.confidence_engine import ConfidenceEngine
from app.validation.hallucination_guard import HallucinationGuard


class AgentRouter:
    """
    Merkezi Agent Orchestrator.

    API katmanı yalnızca bu sınıfı kullanır.
    Tüm agent'ların çalışma sırasını yönetir.
    """

    def __init__(self) -> None:
        logger.info("Agent Router initialized.")

    def analyze_cv(self, question: str) -> str:
        """
        CV Agent'i çalıştırır.
        """
        logger.info("Routing request -> CV Agent")

        return analyze_cv(question)

    def analyze_job(self, question: str) -> str:
        """
        Job Agent'i çalıştırır.
        """
        logger.info("Routing request -> Job Agent")

        return analyze_job(question)

    def analyze_match(self):
        """
        Matching pipeline.

        Flow:
            Matching Agent
                    ↓
            JSON Parser
                    ↓
            Score Engine
                    ↓
            Decision Engine
                    ↓
            MatchingResult
        """

        logger.info("Routing request -> Matching Agent")

        # 1. Gemini'den ham JSON cevabını al
        raw_response = analyze_match()

        # 2. JSON -> MatchingResult
        report = parse_matching_response(raw_response)

        # 3. LLM çıktısını doğrula
        report = HallucinationGuard.validate(report)

        # 4. Deterministik skoru hesapla
        report.overall_score = ScoreEngine.calculate_score(report)

        # 5. Nihai işe alım kararını üret
        report.recommendation = DecisionEngine.evaluate(report)

        report.interview_questions = InterviewQuestionGenerator.generate(report)

        report.confidence_score = ConfidenceEngine.calculate(report)

        logger.info(
            "Matching pipeline completed successfully."
        )

        return report