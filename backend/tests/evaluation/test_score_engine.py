from app.evaluation.score_engine import ScoreEngine
from app.schemas.matching_result import MatchingResult


def test_calculate_score_returns_valid_score():

    report = MatchingResult(
        technical_score=90,
        experience_score=80,
        education_score=80,
        project_score=90,
        soft_skill_score=85,
        language_score=95,
        matched_skills=["Python", "FastAPI", "SQL"],
        missing_skills=["Docker"],
    )

    score = ScoreEngine.calculate_score(report)

    assert isinstance(score, int)
    assert 0 <= score <= 100