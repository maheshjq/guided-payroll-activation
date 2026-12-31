"""Error envelope: {"error": CODE, "message": text, "details": {...}} (api_contract.md)."""

import sqlite3

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from onboardx.domain.errors import OnboardXError

STATUS_BY_CODE = {
    "UNAUTHENTICATED": 401,
    "FORBIDDEN": 403,
    "NOT_FOUND": 404,
    "INVALID_ONBOARDING_STATE": 409,
    "RULE_VERSION_IMMUTABLE": 409,
    "CASE_IMMUTABLE": 409,
    "VALIDATION_ERROR": 422,
    "CHECKLIST_INCOMPLETE": 422,
}
_HTTP_CODES = {401: "UNAUTHENTICATED", 403: "FORBIDDEN", 404: "NOT_FOUND", 405: "NOT_FOUND"}


def envelope(status: int, code: str, message: str, details: dict | None = None) -> JSONResponse:
    return JSONResponse(status_code=status, content={"error": code, "message": message, "details": details or {}})


async def _domain_error(_: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, OnboardXError)
    return envelope(STATUS_BY_CODE.get(exc.code, 400), exc.code, exc.message, exc.details)


async def _request_validation(_: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, RequestValidationError)
    fields = {".".join(str(p) for p in err["loc"][1:]) or "body": err["msg"] for err in exc.errors()}
    return envelope(422, "VALIDATION_ERROR", "Request is invalid", {"fields": fields})


async def _http_error(_: Request, exc: Exception) -> JSONResponse:
    assert isinstance(exc, StarletteHTTPException)
    code = _HTTP_CODES.get(exc.status_code, "ERROR")
    return envelope(exc.status_code, code, str(exc.detail))


async def _storage_refusal(_: Request, exc: Exception) -> JSONResponse:
    """Last line of defence: a trigger refused a write that the services should have prevented."""
    text = str(exc)
    for code in ("CASE_IMMUTABLE", "INVALID_ONBOARDING_STATE", "RULE_VERSION_IMMUTABLE"):
        if code in text:
            return envelope(409, code, "The change was refused by the audit store")
    return envelope(409, "CASE_IMMUTABLE", "The change was refused by the audit store")


def install_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(OnboardXError, _domain_error)
    app.add_exception_handler(RequestValidationError, _request_validation)
    app.add_exception_handler(StarletteHTTPException, _http_error)
    app.add_exception_handler(sqlite3.IntegrityError, _storage_refusal)
