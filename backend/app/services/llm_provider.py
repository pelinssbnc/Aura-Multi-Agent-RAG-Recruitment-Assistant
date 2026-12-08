from __future__ import annotations

from app.core.config import settings


def is_cloud_llm_available() -> bool:
    """Gemini kullanılabilir mi (anahtar var ve zorunlu çevrimdışı mod kapalı)."""
    if settings.FORCE_OFFLINE:
        return False
    key = (settings.GOOGLE_API_KEY or "").strip()
    return bool(key)


def current_analysis_mode() -> str:
    return "cloud" if is_cloud_llm_available() else "offline"