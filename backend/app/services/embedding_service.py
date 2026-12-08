import time

import google.generativeai as genai

from app.core.config import settings
from app.core.logger import logger


# Gemini API anahtarını yükle
genai.configure(api_key=settings.GOOGLE_API_KEY)


def create_embedding(text: str) -> list[float]:
    """
    Verilen metin için Gemini embedding oluşturur.
    """

    logger.info("Embedding generation started.")

    start_time = time.perf_counter()

    try:
        response = genai.embed_content(
            model="models/text-embedding-004",
            content=text,
            task_type="retrieval_document"
        )

        embedding = response["embedding"]

        elapsed = time.perf_counter() - start_time

        logger.info(
            f"Embedding created successfully. "
            f"Dimension: {len(embedding)} | "
            f"Time: {elapsed:.2f} sec"
        )

        return embedding

    except Exception:
        logger.exception("Embedding generation failed.")
        raise