"""FastAPI application entry point for the RAA Generative UI demonstration.

Adapted under ref-raa-demo GOV-001 AUTH-059 from Task 16 ``api/main.py`` (commit 26ebe131).

Engineering-time demonstration only (ref-raa-demo CLAUDE.md §10): local machine, no
deployment. Wires the single RAA views router and applies a minimal CORS
policy scoped to the local Vite ports.

Nothing here does I/O at import time beyond what FastAPI itself does.
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import raa_views, uispec_generate

# Local-dev origins only. The Vite dev server is 5173; the Vite preview
# server is 4173. In dev, the Vite proxy makes /api/* same-origin, so most
# requests never trigger a preflight — this CORS config is the safety net
# for the case where the built assets are served from a different local
# origin. No wildcard, no credentials, GET and POST only (POST for the
# model-generation route, ref-raa-demo GOV-001 AUTH-068). This is NOT a production
# policy.
_ALLOWED_LOCAL_ORIGINS = [
    "http://localhost:5173",
    "http://localhost:4173",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:4173",
]


def create_app() -> FastAPI:
    app = FastAPI(
        title="RAA Generative UI demonstration — engineering-time, local only",
        version="0.0.0",
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=_ALLOWED_LOCAL_ORIGINS,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
        allow_credentials=False,
    )
    app.include_router(raa_views.router)
    app.include_router(uispec_generate.router)
    return app


app = create_app()
