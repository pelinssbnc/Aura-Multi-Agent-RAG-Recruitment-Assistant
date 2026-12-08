import time

from google import genai
from google.genai import types

from app.core.config import settings
from app.core.logger import logger
from app.services.llm_provider import is_cloud_llm_available

_client: genai.Client | None = None


def _model_name() -> str:
    return settings.GEMINI_MODEL


def _get_client() -> genai.Client:
    global _client
    if _client is None:
        if not is_cloud_llm_available():
            raise RuntimeError(
                "Cloud LLM kullanılamıyor. FORCE_OFFLINE veya GOOGLE_API_KEY eksik."
            )
        _client = genai.Client(api_key=settings.GOOGLE_API_KEY)
    return _client


def _strip_fences(text: str) -> str:
    text = text.strip()
    if text.startswith("```json"):
        text = text.replace("```json", "", 1)
    if text.startswith("```"):
        text = text.replace("```", "", 1)
    if text.endswith("```"):
        text = text[:-3]
    return text.strip()


def generate_response(prompt: str) -> str:
    """
    Sends a prompt to Gemini and returns the raw text response.
    """

    retries = 3
    model = _model_name()

    for attempt in range(retries):

        try:

            logger.info(
                f"Sending request to Gemini ({model}) | Attempt {attempt + 1}"
            )

            start = time.perf_counter()

            response = _get_client().models.generate_content(
                model=model,
                contents=prompt,
            )

            elapsed = time.perf_counter() - start

            logger.info(
                f"Gemini response received successfully. "
                f"Time: {elapsed:.2f} sec"
            )

            if not response.text:
                raise RuntimeError("Gemini boş yanıt döndürdü.")

            return _strip_fences(response.text)

        except Exception as exc:

            logger.warning(
                f"Gemini request failed. "
                f"Attempt {attempt + 1}/{retries}. "
                f"Error: {exc}"
            )

            if attempt == retries - 1:

                logger.exception(
                    "Gemini failed after all retry attempts."
                )

                raise

            time.sleep(2)


def generate_json(prompt: str) -> str:
    """
  Gemini'den JSON formatında yapılandırılmış yanıt ister.
    """

    retries = 3
    model = _model_name()

    for attempt in range(retries):
        try:
            logger.info(
                f"Sending JSON request to Gemini ({model}) | Attempt {attempt + 1}"
            )
            start = time.perf_counter()

            response = _get_client().models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.4,
                ),
            )

            elapsed = time.perf_counter() - start
            logger.info(f"Gemini JSON response OK. Time: {elapsed:.2f} sec")

            if not response.text:
                raise RuntimeError("Gemini boş JSON döndürdü.")

            return _strip_fences(response.text)

        except Exception as exc:
            logger.warning(
                f"Gemini JSON failed ({attempt + 1}/{retries}): {exc}"
            )
            if attempt == retries - 1:
                logger.exception("Gemini JSON failed after all retries.")
                raise
            time.sleep(2)