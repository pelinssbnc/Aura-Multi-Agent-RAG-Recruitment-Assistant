from __future__ import annotations

from functools import lru_cache

from chromadb.utils import embedding_functions

from app.core.logger import logger


@lru_cache(maxsize=1)
def _embedding_function():
    logger.info("Initializing local embedding model (all-MiniLM-L6-v2).")
    return embedding_functions.DefaultEmbeddingFunction()


def create_local_embedding(text: str) -> list[float]:
    vectors = _embedding_function()([text])
    return vectors[0]