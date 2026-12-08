import time

from app.core.config import settings
from app.core.logger import logger

from app.rag.embedding_service import create_embedding
from app.rag.vector_store import get_collection


def retrieve(
    question: str,
    collection_name: str,
    n_results: int = settings.TOP_K
):
    """
    Verilen koleksiyonda semantik arama yapar.
    """

    logger.info(
        f"Retrieval started | Collection: {collection_name}"
    )

    start_time = time.perf_counter()

    try:

        collection = get_collection(collection_name)

        logger.info("Creating query embedding...")

        query_embedding = create_embedding(question)

        logger.info(
            f"Searching top {n_results} similar chunks..."
        )

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )

        elapsed = time.perf_counter() - start_time

        documents = results.get("documents", [[]])[0]

        logger.info(
            f"Retrieval completed | "
            f"Results: {len(documents)} | "
            f"Time: {elapsed:.2f} sec"
        )

        return results

    except Exception:
        logger.exception("Retriever failed.")
        raise