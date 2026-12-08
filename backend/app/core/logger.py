import logging
from pathlib import Path

from app.core.config import settings

# Log klasörünü oluştur
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# Log dosyası
LOG_FILE = LOG_DIR / "app.log"

# Ortak logger
logger = logging.getLogger("recruitment-assistant")

# .env'den log seviyesini oku (INFO varsayılan)
logger.setLevel(getattr(logging, settings.LOG_LEVEL.upper(), logging.INFO))

# Uvicorn reload olduğunda handler'ların tekrar eklenmesini engelle
if not logger.handlers:

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # Dosyaya yaz
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)

    # Terminale yaz
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)