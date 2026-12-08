from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.logger import logger
from app.exceptions.custom_exceptions import InterviewGenerationError


def register_exception_handlers(app: FastAPI) -> None:
    """
    Registers global exception handlers.
    """

    @app.exception_handler(InterviewGenerationError)
    async def interview_error_handler(
        request: Request,
        exc: InterviewGenerationError,
    ):
        logger.exception("InterviewGenerationError occurred.")
        return JSONResponse(
            status_code=502,
            content={
                "success": False,
                "error": {
                    "type": "InterviewGenerationError",
                    "message": str(exc),
                },
            },
        )

    @app.exception_handler(ValueError)
    async def value_error_handler(
        request: Request,
        exc: ValueError,
    ):
        logger.exception("ValueError occurred.")

        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "error": {
                    "type": "ValueError",
                    "message": str(exc),
                },
            },
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(
        request: Request,
        exc: Exception,
    ):
        logger.exception("Unhandled exception occurred.")

        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": {
                    "type": exc.__class__.__name__,
                    "message": "Internal Server Error",
                },
            },
        )