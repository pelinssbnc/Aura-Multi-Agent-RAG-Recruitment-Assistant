from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.config import settings
from app.core.logger import logger


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=settings.CHUNK_SIZE,
    chunk_overlap=settings.CHUNK_OVERLAP,
    separators=[
        "\n\n",
        "\n",
        " ",
        ""
    ]
)


def split_text(text: str):
    """
    Metni production seviyesinde chunk'lara ayırır.
    """

    logger.info(
        f"Chunking started. "
        f"Chunk Size: {settings.CHUNK_SIZE} | "
        f"Overlap: {settings.CHUNK_OVERLAP}"
    )

    chunks = text_splitter.split_text(text)

    logger.info(
        f"Chunking completed. Total chunks created: {len(chunks)}"
    )

    return chunks