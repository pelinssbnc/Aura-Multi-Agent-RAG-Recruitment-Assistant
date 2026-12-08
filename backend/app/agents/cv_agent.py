import time

from app.core.logger import logger

from app.rag.retriever import retrieve
from app.services.gemini_service import generate_response


def analyze_cv(question: str) -> str:
    """
    CV üzerinde semantik arama yapar ve Gemini ile analiz oluşturur.
    """

    logger.info("CV Agent started.")

    start_time = time.perf_counter()

    try:

        results = retrieve(
            question=question,
            collection_name="cv_documents"
        )

        documents = results["documents"][0]

        logger.info(
            f"Retriever returned {len(documents)} chunks."
        )

        context = "\n\n".join(documents)

        logger.info(
            f"Context length: {len(context)} characters."
        )

        prompt = f"""
Sen deneyimli bir teknik işe alım uzmanısın.

Aşağıdaki CV bilgilerini incele.

CV:

{context}

Soru:

{question}

Kısa, net ve profesyonel cevap ver.
"""

        logger.info("Sending prompt to Gemini.")

        response = generate_response(prompt)

        elapsed = time.perf_counter() - start_time

        logger.info(
            f"CV Agent completed successfully. "
            f"Time: {elapsed:.2f} sec"
        )

        return response

    except Exception:
        logger.exception("CV Agent failed.")
        raise