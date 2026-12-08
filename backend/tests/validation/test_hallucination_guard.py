from app.schemas.matching_result import MatchingResult
from app.validation.hallucination_guard import HallucinationGuard


def test_duplicate_values_are_removed():

    report = MatchingResult(
        matched_skills=[
            "Python",
            "Python",
            " FastAPI ",
            "fastapi",
        ]
    )

    cleaned = HallucinationGuard.validate(report)

    assert cleaned.matched_skills == [
        "Python",
        "FastAPI",
    ]


def test_empty_values_are_removed():

    report = MatchingResult(
        matched_skills=[
            "",
            " ",
            "Python",
        ]
    )

    cleaned = HallucinationGuard.validate(report)

    assert cleaned.matched_skills == [
        "Python"
    ]


def test_none_lists_are_handled():

    report = MatchingResult()

    cleaned = HallucinationGuard.validate(report)

    assert cleaned.matched_skills == []
    assert cleaned.missing_skills == []


def test_summary_is_trimmed():

    report = MatchingResult(
        summary="   Test Summary   "
    )

    cleaned = HallucinationGuard.validate(report)

    assert cleaned.summary == "Test Summary"