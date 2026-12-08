from typing import Any

import chromadb
from chromadb.api.models.Collection import Collection

from app.core.config import settings
from app.core.logger import logger
from app.rag.embedding_dims import active_embedding_dimension


client = chromadb.PersistentClient(
    path=settings.CHROMA_DB_PATH
)

COLLECTION_NAMES = ("cv_documents", "job_documents")


def _stored_dimension(collection: Collection) -> int | None:
    meta = collection.metadata or {}
    raw = meta.get("embedding_dim")
    if raw is not None:
        try:
            return int(raw)
        except (TypeError, ValueError):
            pass

    peek = collection.get(limit=1, include=["embeddings"])
    embeddings = peek.get("embeddings")
    if embeddings is None or len(embeddings) == 0:
        return None
    first = embeddings[0]
    if first is None:
        return None
    return len(first)


def _reset_collection(collection_name: str, reason: str) -> None:
    logger.warning(f"Chroma koleksiyonu sıfırlanıyor: {collection_name} ({reason})")
    try:
        client.delete_collection(collection_name)
    except Exception:
        logger.exception(f"Koleksiyon silinemedi: {collection_name}")


def ensure_collections_compatible() -> None:
    """Uygulama açılışında embedding boyutu uyumsuz koleksiyonları temizler."""
    target = active_embedding_dimension()
    for name in COLLECTION_NAMES:
        try:
            col = client.get_collection(name)
        except Exception:
            continue
        stored = _stored_dimension(col)
        if stored is not None and stored != target:
            _reset_collection(name, f"{stored} -> {target}")


def get_collection(collection_name: str) -> Collection:
    """
    İstenen ChromaDB koleksiyonunu döndürür.
    Koleksiyon yoksa otomatik oluşturur.
    Embedding boyutu değiştiyse koleksiyon yeniden oluşturulur.
    """

    logger.info(f"Getting collection: {collection_name}")

    target_dim = active_embedding_dimension()

    try:
        existing = client.get_collection(collection_name)
        stored = _stored_dimension(existing)
        if stored is not None and stored != target_dim:
            _reset_collection(
                collection_name,
                f"beklenen {target_dim}, mevcut {stored}",
            )
    except Exception:
        pass

    return client.get_or_create_collection(
        name=collection_name,
        metadata={"embedding_dim": target_dim},
    )


def add_document(
    collection_name: str,
    document_id: str,
    text: str,
    embedding: list[float],
    metadata: dict[str, Any]
) -> None:
    """
    Belirtilen koleksiyona tek bir chunk ekler.
    """

    collection = get_collection(collection_name)

    try:
        collection.add(
            ids=[document_id],
            documents=[text],
            embeddings=[embedding],
            metadatas=[metadata],
        )
    except Exception as exc:
        msg = str(exc).lower()
        if "dimension" in msg:
            _reset_collection(collection_name, "add sırasında boyut hatası")
            collection = get_collection(collection_name)
            collection.add(
                ids=[document_id],
                documents=[text],
                embeddings=[embedding],
                metadatas=[metadata],
            )
        else:
            raise

    logger.info(
        f"Chunk added | "
        f"Collection: {collection_name} | "
        f"ID: {document_id}"
    )


def delete_document(
    collection_name: str,
    filename: str
) -> None:
    """
    Aynı dosyaya ait eski chunk'ları siler.
    """

    collection = get_collection(collection_name)

    results = collection.get(
        where={
            "filename": filename
        }
    )

    ids = results.get("ids", [])

    if ids:
        collection.delete(ids=ids)

        logger.info(
            f"Deleted {len(ids)} old chunks for file: {filename}"
        )
    else:
        logger.info(
            f"No previous chunks found for file: {filename}"
        )


def get_all_documents(
    collection_name: str
) -> dict[str, Any]:
    """
    Koleksiyondaki tüm kayıtları döndürür.
    """

    logger.info(
        f"Fetching all documents from {collection_name}"
    )

    collection = get_collection(collection_name)

    return collection.get()


def get_document_count(
    collection_name: str
) -> int:
    """
    Koleksiyondaki toplam kayıt sayısını döndürür.
    """

    collection = get_collection(collection_name)

    count = collection.count()

    logger.info(
        f"Collection '{collection_name}' contains {count} chunks."
    )

    return count