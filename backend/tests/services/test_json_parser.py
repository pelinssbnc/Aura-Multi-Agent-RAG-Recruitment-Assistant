import pytest

from app.services.json_parser import parse_matching_response
from app.exceptions.custom_exceptions import (
    JsonParsingError,
)


def test_parse_valid_json():

    response = """
    {
        "technical_score": 90,
        "experience_score": 80,
        "education_score": 85,
        "project_score": 88,
        "soft_skill_score": 90,
        "language_score": 95,
        "overall_score": 87,
        "matched_skills": ["Python"],
        "missing_skills": ["Docker"],
        "strengths": [],
        "weaknesses": [],
        "improvements": [],
        "risks": [],
        "interview_focus": [],
        "interview_questions": [],
        "recommendation": "Hire",
        "summary": "Test summary"
    }
    """

    report = parse_matching_response(response)

    assert report.technical_score == 90
    assert report.recommendation == "Hire"


def test_invalid_json():

    response = "{ invalid json }"

    with pytest.raises(JsonParsingError):
        parse_matching_response(response)


def test_empty_response():

    with pytest.raises(JsonParsingError):
        parse_matching_response("")


def test_invalid_json_type():

    response = '["Python", "SQL"]'

    with pytest.raises(JsonParsingError):
        parse_matching_response(response)