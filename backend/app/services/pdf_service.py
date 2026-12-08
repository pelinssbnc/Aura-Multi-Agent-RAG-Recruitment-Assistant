import fitz

from app.core.logger import logger


def extract_text_from_pdf(file_path: str) -> str:
    """
    PDF dosyasını okuyup tüm metni döndürür.
    """

    logger.info(f"Opening PDF: {file_path}")

    try:
        document = fitz.open(file_path)

        logger.info(f"PDF opened successfully. Total pages: {document.page_count}")

        text = ""

        for page_number, page in enumerate(document, start=1):
            logger.info(f"Reading page {page_number}")

            text += page.get_text() + "\n"

        document.close()

        logger.info("PDF extraction completed successfully.")

        return text

    except Exception:
        logger.exception(f"Failed to extract text from PDF: {file_path}")
        raise