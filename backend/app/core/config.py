from dotenv import load_dotenv
import os

load_dotenv()


def _env_bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in ("1", "true", "yes", "on")


class Settings:
    PROJECT_NAME = "AuraMatch"
    BRAND_TAGLINE = "Sadece işinizi değil, auranızı da match'liyorsunuz."
    API_VERSION = "1.0.0"

    # API Keys
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    # Çevrimdışı / yerel mod (Gemini olmadan çalışır)
    FORCE_OFFLINE = _env_bool("FORCE_OFFLINE", False)

    # Logging
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    # Paths
    UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")
    CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "database")

    # RAG Settings
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 500))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 100))
    TOP_K = int(os.getenv("TOP_K", 5))


settings = Settings()