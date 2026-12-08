import re

from app.core.logger import logger


def clean_text(text: str) -> str:
    """
    Metni temizler.
    """

    logger.info("Text cleaning started.")

    original_length = len(text)

    # Satır sonlarını boşluk yap
    text = text.replace("\n", " ")

    # Fazla boşlukları temizle
    text = re.sub(r"\s+", " ", text)

    cleaned_text = text.strip()

    logger.info(
        f"Text cleaning completed. "
        f"Original Length: {original_length} | "
        f"Cleaned Length: {len(cleaned_text)}"
    )

    return cleaned_text