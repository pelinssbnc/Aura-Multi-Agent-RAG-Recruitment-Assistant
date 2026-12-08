import json
import re
from json import JSONDecodeError

from app.core.logger import logger
from app.schemas.matching_result import MatchingResult

from app.exceptions.custom_exceptions import (
    JsonParsingError,
)


def extract_json_object(text: str) -> dict:
    """
    LLM cevabından JSON nesnesi çıkarır (markdown / ek metin toleranslı).
    """

    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*```$", "", cleaned)

    try:
        data = json.loads(cleaned)
        if isinstance(data, dict):
            return data
    except JSONDecodeError:
        pass

    match = re.search(r"\{[\s\S]*\}", cleaned)
    if not match:
        raise JsonParsingError("Yanıtta JSON nesnesi bulunamadı.")

    data = json.loads(match.group(0))
    if not isinstance(data, dict):
        raise JsonParsingError("Beklenen JSON nesnesi değil.")
    return data


def parse_matching_response(
    response: str,
) -> MatchingResult:
    """
    Parses the JSON response returned by Gemini
    into a MatchingResult object.
    """

    logger.info("Parsing matching response.")

    try:

        if not response.strip():
            raise JsonParsingError(
                "Empty response received from Gemini."
            )

        data = extract_json_object(response)
        report = MatchingResult(**data)

        logger.info(
            "Matching response parsed successfully."
        )

        return report

    except JSONDecodeError as exc:

        logger.exception(
            "Invalid JSON returned by Gemini."
        )

        raise JsonParsingError(
            "Gemini returned invalid JSON."
        ) from exc

    except JsonParsingError:
        raise

    except Exception as exc:

        logger.exception(
            "Failed to parse matching response."
        )

        raise JsonParsingError(
            "Unexpected error while parsing matching response."
        ) from exc