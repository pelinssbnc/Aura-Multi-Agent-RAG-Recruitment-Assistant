from __future__ import annotations

import time
import uuid

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

from app.core.logger import logger


class RequestContextMiddleware(BaseHTTPMiddleware):
    """İstek kimliği ve süre ölçümü (yanıt başlıkları)."""

    async def dispatch(self, request: Request, call_next) -> Response:
        request_id = request.headers.get("X-Request-Id", str(uuid.uuid4())[:12])
        start = time.perf_counter()

        response = await call_next(request)

        elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
        response.headers["X-Request-Id"] = request_id
        response.headers["X-Process-Time-Ms"] = str(elapsed_ms)

        if request.url.path not in ("/health", "/"):
            logger.info(
                f"{request.method} {request.url.path} | "
                f"{response.status_code} | {elapsed_ms}ms | id={request_id}"
            )

        return response