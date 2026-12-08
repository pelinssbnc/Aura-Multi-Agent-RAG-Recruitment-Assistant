from app.pipeline.recruitment_pipeline import (
    RecruitmentPipeline,
)

from app.schemas.matching_result import MatchingResult


def test_pipeline_runs_successfully(mocker):

    fake_report = MatchingResult(
        technical_score=90,
        experience_score=80,
        education_score=85,
        project_score=90,
        soft_skill_score=85,
        language_score=95,
        matched_skills=["Python"],
        missing_skills=["Docker"],
        recommendation="Hire",
        summary="Test summary",
    )

    mocker.patch(
        "app.pipeline.recruitment_pipeline.analyze_match",
        return_value="{}",
    )

    mocker.patch(
        "app.pipeline.recruitment_pipeline.parse_matching_response",
        return_value=fake_report,
    )

    mocker.patch(
        "app.pipeline.recruitment_pipeline.HallucinationGuard.validate",
        return_value=fake_report,
    )

    mocker.patch(
        "app.pipeline.recruitment_pipeline.ScoreEngine.calculate_score",
        return_value=88,
    )

    mocker.patch(
        "app.pipeline.recruitment_pipeline.DecisionEngine.evaluate",
        return_value="Hire",
    )

    mocker.patch(
        "app.pipeline.recruitment_pipeline.InterviewQuestionGenerator.generate",
        return_value=[
            "Question 1",
            "Question 2",
            "Question 3",
        ],
    )

    mocker.patch(
        "app.pipeline.recruitment_pipeline.ConfidenceEngine.calculate",
        return_value=95,
    )

    pipeline = RecruitmentPipeline()

    result = pipeline.run()

    assert result.overall_score == 88
    assert result.confidence_score == 95
    assert result.recommendation == "Hire"
    assert len(result.interview_questions) == 3