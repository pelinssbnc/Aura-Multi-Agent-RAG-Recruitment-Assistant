from __future__ import annotations

from app.rag.embedding_service import create_embedding

_cached_dimension: int | None = None


def active_embedding_dimension() -> int:
    """Aktif embedding sağlayıcısının vektör boyutu."""
    global _cached_dimension
    if _cached_dimension is None:
        _cached_dimension = len(create_embedding("dimension-probe"))
    return _cached_dimension