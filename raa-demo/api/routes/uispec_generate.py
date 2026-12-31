"""Model-generation route: POST /api/raa/views/{view}/generate.

Newly written under ref-raa-demo GOV-001 AUTH-068 (HRD-054 D-54-1, D-54-3, D-54-6).
Engineering-time demonstration only (ref-raa-demo CLAUDE.md §10): local machine.

Request: an empty body or exactly {} — there is no prompt field and no other
user input. Any other body is rejected (422 request_invalid).

Sequence: view check → gateway (from fail-closed configuration) → size cap →
strict JSON parse → validate(layout, view, expected_source="model") →
mandatory completeness → ONLY THEN load_payload(view) → {layout, payload,
diagnostics}. A rejected layout is never repaired and never replaced by a
fixture. Every response carries Cache-Control: no-store. Nothing is logged.
"""

from __future__ import annotations

import json
from typing import Any

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from adapter.report_adapter import load_payload
from ai.config import GatewayConfig, load_config
from ai.errors import GenerationError
from ai.gateway import ModelGateway, create_gateway
from ai.uispec import generate_layout
from domain.validator import APPROVED_VIEWS

router = APIRouter()

_NO_STORE = {"Cache-Control": "no-store"}
_MAX_REQUEST_BYTES = 64


def _respond(status_code: int, content: Any) -> JSONResponse:
    return JSONResponse(status_code=status_code, content=content, headers=_NO_STORE)


class _Generation:
    """Resolved per request so configuration is read fail-closed every time."""

    def __init__(self, config: GatewayConfig, gateway: ModelGateway) -> None:
        self.config = config
        self.gateway = gateway


def get_generation() -> _Generation:
    config = load_config()
    return _Generation(config, create_gateway(config))


def _resolve_generation() -> Any:
    try:
        return get_generation()
    except GenerationError as err:
        return err


async def _body_ok(request: Request) -> bool:
    raw = await request.body()
    if len(raw) > _MAX_REQUEST_BYTES:
        return False
    if raw.strip() == b"":
        return True
    try:
        value = json.loads(raw)
    except ValueError:
        return False
    return value == {}


@router.post("/api/raa/views/{view}/generate")
async def generate_raa_view(view: str, request: Request,
                            generation: Any = Depends(_resolve_generation)) -> JSONResponse:
    if view not in APPROVED_VIEWS:
        return _respond(404, {"error": "not_found", "detail": "unknown view"})
    if not await _body_ok(request):
        return _respond(422, {"error": "request_invalid", "detail": "the request body must be empty or {}"})
    if isinstance(generation, GenerationError):
        return _respond(generation.status, generation.body())
    try:
        layout = generate_layout(view, generation.gateway, generation.config)
    except GenerationError as err:
        return _respond(err.status, err.body())
    payload, diagnostics = load_payload(view)
    return _respond(200, {"layout": layout, "payload": payload, "diagnostics": diagnostics})
