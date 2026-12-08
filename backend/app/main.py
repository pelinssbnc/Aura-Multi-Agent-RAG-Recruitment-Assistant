from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.core.config import settings
from app.core.logger import logger
from app.middleware.exception_handler import (
    register_exception_handlers,
)
from app.middleware.request_context import RequestContextMiddleware
from app.rag.vector_store import ensure_collections_compatible
from app.services.llm_provider import current_analysis_mode, is_cloud_llm_available


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifecycle events.
    """

    logger.info("=" * 60)
    logger.info(f"{settings.PROJECT_NAME} v{settings.API_VERSION}")
    logger.info(f"Analiz modu: {current_analysis_mode()}")
    logger.info(f"Bulut LLM: {'aktif' if is_cloud_llm_available() else 'kapalı'}")
    ensure_collections_compatible()
    logger.info("Swagger: http://127.0.0.1:8000/docs")
    logger.info("=" * 60)

    yield

    logger.info("=" * 60)
    logger.info("Application stopped.")
    logger.info("=" * 60)


API_DESCRIPTION = """
**AuraMatch** — CV ve iş ilanını PDF üzerinden alır, vektör veritabanına indeksler ve
çok ajanlı RAG pipeline ile eşleştirme raporu üretir.

### Modlar
- **cloud** — Gemini ile derin analiz (`GOOGLE_API_KEY`)
- **offline** — Yerel embedding + kural tabanlı skorlama

### Akış
1. `POST /upload/cv` — Aday belgesi
2. `POST /upload/job` — İlan belgesi
3. `POST /analyze/match` — Nihai rapor
"""

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.API_VERSION,
    description=API_DESCRIPTION,
    contact={
        "name": "AuraMatch",
    },
    license_info={"name": "MIT"},
    openapi_tags=[
        {"name": "Sistem", "description": "Sağlık ve yapılandırma"},
        {"name": "Belgeler", "description": "PDF yükleme ve indeksleme"},
        {"name": "Analiz", "description": "Eşleştirme ve skorlama"},
    ],
    lifespan=lifespan,
)

app.add_middleware(RequestContextMiddleware)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global Exception Handlers
register_exception_handlers(app)

# API Routes
app.include_router(router)

logger.info("Routes loaded successfully.")