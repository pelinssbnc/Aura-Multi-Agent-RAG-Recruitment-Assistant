import os
import shutil

from fastapi import UploadFile

from app.core.logger import logger
from app.schemas.document_schema import DocumentResponse

from app.services.pdf_service import extract_text_from_pdf
from app.services.text_service import clean_text
from app.services.chunk_service import split_text

from app.rag.embedding_service import create_embedding
from app.rag.vector_store import (
    add_document,
    delete_document
)


def process_document(
    file: UploadFile,
    document_type: str
) -> DocumentResponse:
    """
    Kullanıcıdan yüklenen belgeyi işler ve ilgili ChromaDB koleksiyonuna kaydeder.
    """

    logger.info(f"Processing started | File: {file.filename} | Type: {document_type}")

    upload_folder = f"uploads/{document_type}"
    os.makedirs(upload_folder, exist_ok=True)

    file_path = os.path.join(upload_folder, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    logger.info(f"File saved successfully: {file_path}")

    raw_text = extract_text_from_pdf(file_path)
    logger.info("PDF text extracted successfully.")

    cleaned_text = clean_text(raw_text)
    logger.info("Text cleaned successfully.")

    chunks = split_text(cleaned_text)
    logger.info(f"Text split into {len(chunks)} chunks.")

    collection_name = f"{document_type}_documents"

    delete_document(
        collection_name=collection_name,
        filename=file.filename
    )

    logger.info("Old document (if any) removed from ChromaDB.")

    for index, chunk in enumerate(chunks):

        embedding = create_embedding(chunk)

        metadata = {
            "filename": file.filename,
            "document_type": document_type,
            "chunk_index": index
        }

        add_document(
            collection_name=collection_name,
            document_id=f"{file.filename}_{index}",
            text=chunk,
            embedding=embedding,
            metadata=metadata
        )

    logger.info(
        f"Document indexed successfully | "
        f"Collection: {collection_name} | "
        f"Chunks: {len(chunks)}"
    )

    preview = cleaned_text[:240] + ("…" if len(cleaned_text) > 240 else "")

    return DocumentResponse(
        filename=file.filename,
        document_type=document_type,
        text=preview,
        chunk_count=len(chunks),
    )