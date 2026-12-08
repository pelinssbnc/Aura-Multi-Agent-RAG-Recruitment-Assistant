from app.decision.decision_engine import DecisionEngine
from app.schemas.matching_result import MatchingResult


def test_strong_hire_decision():

    report = MatchingResult(
        overall_score=95,
        technical_score=95,
        experience_score=90,
        missing_skills=["Docker"],
    )

    decision = DecisionEngine.evaluate(report)

    assert decision == "Strong Hire"


def test_hire_decision():

    report = MatchingResult(
        overall_score=82,
        technical_score=80,
        experience_score=70,
        missing_skills=["Docker", "Azure"],
    )

    decision = DecisionEngine.evaluate(report)

    assert decision == "Hire"


def test_interview_decision():

    report = MatchingResult(
        overall_score=65,
        technical_score=65,
        experience_score=50,
        missing_skills=[
            "Docker",
            "Azure",
            "Kubernetes",
        ],
    )

    decision = DecisionEngine.evaluate(report)

    assert decision == "Interview"


def test_reject_decision():

    report = MatchingResult(
        overall_score=45,
        technical_score=40,
        experience_score=30,
        missing_skills=[
            "Docker",
            "Azure",
            "Kubernetes",
            "CI/CD",
        ],
    )

    decision = DecisionEngine.evaluate(report)

    assert decision == "Reject"