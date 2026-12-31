"""Correlation-ID middleware (NFR-06): every response carries X-Correlation-ID."""

import logging
import re
import time
import uuid
from collections.abc import Awaitable, Callable

from starlette.requests import Request
from starlette.responses import Response

from onboardx.infra.logging_setup import case_id_var, correlation_id_var

HEADER = "X-Correlation-ID"
_CASE_IN_PATH = re.compile(r"OBX-\d{6}")
_SAFE_ID = re.compile(r"^[A-Za-z0-9._-]{1,128}$")
log = logging.getLogger("onboardx.http")


async def correlation_id_middleware(
    request: Request, call_next: Callable[[Request], Awaitable[Response]]
) -> Response:
    incoming = request.headers.get(HEADER, "")
    correlation_id = incoming if _SAFE_ID.match(incoming) else uuid.uuid4().hex
    case_match = _CASE_IN_PATH.search(request.url.path)
    token_c = correlation_id_var.set(correlation_id)
    token_k = case_id_var.set(case_match.group(0) if case_match else None)
    started = time.perf_counter()
    try:
        response = await call_next(request)
        response.headers[HEADER] = correlation_id
        log.info(
            "request completed",
            extra={
                "method": request.method,
                "path": request.url.path,
                "status": response.status_code,
                "duration_ms": int((time.perf_counter() - started) * 1000),
            },
        )
        return response
    finally:
        correlation_id_var.reset(token_c)
        case_id_var.reset(token_k)
