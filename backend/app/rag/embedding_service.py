from __future__ import annotations

from google import genai

from app.core.config import settings
from app.core.logger import logger
from app.rag.local_embedding import create_local_embedding
from app.services.llm_provider import is_cloud_llm_available

_client: genai.Client | None = None


def _get_gemini_client() -> genai.Client:
    global _client
    if _client is None:
        _client = genai.Client(api_key=settings.GOOGLE_API_KEY)
    return _client


def create_embedding(text: str) -> list[float]:
    """
    Verilen metin için embedding oluşturur.
    Önce Gemini; başarısız olursa veya çevrimdışı modda yerel model.
    """

    if is_cloud_llm_available():
        try:
            response = _get_gemini_client().models.embed_content(
                model="gemini-embedding-001",
                contents=text,
            )
            return response.embeddings[0].values
        except Exception as exc:
            logger.warning(
                f"Gemini embedding failed, falling back to local model: {exc}"
            )

    return create_local_embedding(text)