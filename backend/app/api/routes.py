from __future__ import annotations

import time

from fastapi import APIRouter, File, UploadFile

from app.api.deps import validate_pdf_upload
from app.core.config import settings
from app.core.logger import logger
from app.orchestration.agent_router import AgentRouter
from app.schemas.analysis_schema import HealthResponse, MatchResponse
from app.services.document_service import process_document
from app.services.llm_provider import current_analysis_mode, is_cloud_llm_available

router = APIRouter()

agent_router = AgentRouter()


@router.get(
    "/",
    response_model=HealthResponse,
    tags=["Sistem"],
    summary="Kök sağlık kontrolü",
)
@router.get(
    "/health",
    response_model=HealthResponse,
    tags=["Sistem"],
    summary="Detaylı sağlık ve mod bilgisi",
)
def health():
    logger.info("Health check endpoint called.")

    return HealthResponse(
        status="running",
        project=settings.PROJECT_NAME,
        version=settings.API_VERSION,
        tagline=settings.BRAND_TAGLINE,
        analysis_mode=current_analysis_mode(),
        cloud_llm_available=is_cloud_llm_available(),
        features=[
            "PDF çıkarma ve chunking",
            "ChromaDB vektör arama",
            "Çoklu ajan eşleştirme",
            "Deterministik skor motoru",
            "Çevrimdışı yerel analiz",
        ],
        docs={
            "swagger": "/docs",
            "redoc": "/redoc",
            "openapi": "/openapi.json",
        },
    )


@router.post(
    "/upload/cv",
    tags=["Belgeler"],
    summary="Aday CV yükle",
    response_description="İndekslenmiş belge özeti",
)
async def upload_cv(file: UploadFile = File(..., description="PDF formatında CV")):
    logger.info(f"CV upload request received: {file.filename}")
    validate_pdf_upload(file)

    started = time.perf_counter()
    try:
        result = process_document(file, "cv")
        elapsed = round((time.perf_counter() - started) * 1000, 2)
        logger.info("CV uploaded successfully.")
        return result.model_copy(
            update={
                "message": f"CV başarıyla indekslendi ({result.chunk_count} parça).",
                "duration_ms": elapsed,
            }
        )
    except Exception:
        logger.exception("Error while uploading CV.")
        raise


@router.post(
    "/upload/job",
    tags=["Belgeler"],
    summary="İş ilanı yükle",
    response_description="İndekslenmiş belge özeti",
)
async def upload_job(
    file: UploadFile = File(..., description="PDF formatında iş tanımı"),
):
    logger.info(f"Job upload request received: {file.filename}")
    validate_pdf_upload(file)

    started = time.perf_counter()
    try:
        result = process_document(file, "job")
        elapsed = round((time.perf_counter() - started) * 1000, 2)
        logger.info("Job uploaded successfully.")
        return result.model_copy(
            update={
                "message": (
                    f"İş ilanı başarıyla indekslendi ({result.chunk_count} parça)."
                ),
                "duration_ms": elapsed,
            }
        )
    except Exception:
        logger.exception("Error while uploading Job Description.")
        raise


@router.post(
    "/analyze/match",
    response_model=MatchResponse,
    tags=["Analiz"],
    summary="CV–ilan eşleştirme analizi",
    response_description="Skorlar, öneri ve mülakat soruları",
)
def analyze():
    logger.info("Match analysis requested.")
    started = time.perf_counter()

    report = agent_router.analyze_match()
    elapsed = round((time.perf_counter() - started) * 1000, 2)

    logger.info(f"Match analysis completed in {elapsed}ms.")

    return MatchResponse(
        report=report,
        analysis_mode=current_analysis_mode(),
        duration_ms=elapsed,
    )