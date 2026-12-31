"""RAA views route: GET /api/raa/views/{view}.

Created under ref-raa-demo GOV-001 AUTH-060 (HRD-046). Engineering-time demonstration
only (ref-raa-demo CLAUDE.md §10): local machine, no deployment.

For one of the four approved views this route:
  1. loads the deterministic fixture layout for that view (layout, binding
     keys and approved labels only — no assurance value);
  2. validates the layout with domain.validator before serving it; an
     invalid layout is never served or repaired;
  3. builds the payload in memory with adapter.report_adapter, which reads
     only the three pinned validation reports and fails closed per report;
  4. returns {layout, payload, diagnostics} with Cache-Control: no-store.

Any other view gets a fixed 404. Every response, including errors, carries
Cache-Control: no-store. Nothing is logged, cached or written: the payload
exists only for the duration of the request (ref-raa-demo CLAUDE.md §10 (d)).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from adapter.report_adapter import load_payload
from domain.validator import validate

router = APIRouter()

_FIXTURE_DIR = Path(__file__).resolve().parents[2] / "fixtures" / "layouts"

# The fixture path is chosen from this fixed map. The view value is a key
# lookup, never a path fragment.
_FIXTURES: dict[str, Path] = {
    "overview": _FIXTURE_DIR / "overview.json",
    "findings": _FIXTURE_DIR / "findings.json",
    "governance": _FIXTURE_DIR / "governance.json",
    "recommendations": _FIXTURE_DIR / "recommendations.json",
}

_NO_STORE = {"Cache-Control": "no-store"}


def _respond(status_code: int, content: Any) -> JSONResponse:
    return JSONResponse(status_code=status_code, content=content, headers=_NO_STORE)


@router.get("/api/raa/views/{view}")
def get_raa_view(view: str) -> JSONResponse:
    fixture = _FIXTURES.get(view)
    if fixture is None:
        return _respond(404, {"error": "not_found", "detail": "unknown view"})

    try:
        with fixture.open("r", encoding="utf-8") as fh:
            layout = json.load(fh)
    except (OSError, ValueError):
        return _respond(500, {"error": "layout_unavailable", "detail": "fixture layout could not be loaded"})

    result = validate(layout, view)
    if not result.valid:
        # Rule slugs and paths only; no message text.
        return _respond(500, {
            "error": "layout_invalid",
            "detail": [f"[{e.rule}] {e.path}" for e in result.errors],
        })

    payload, diagnostics = load_payload(view)
    return _respond(200, {"layout": layout, "payload": payload, "diagnostics": diagnostics})
