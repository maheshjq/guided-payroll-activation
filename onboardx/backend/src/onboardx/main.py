"""Application entry point: `uvicorn onboardx.main:app`."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from onboardx.api.errors import install_error_handlers
from onboardx.api.routers import admin, cases, public, staff
from onboardx.infra.db import connect
from onboardx.infra.logging_setup import configure_logging
from onboardx.infra.middleware import correlation_id_middleware
from onboardx.infra.migrations import apply_migrations
from onboardx.infra.settings import Settings, load_settings
from onboardx.services.ports import Clock

log = logging.getLogger("onboardx.main")


def _utc_now() -> datetime:
    return datetime.now(UTC)


def _serve_frontend(app: FastAPI, dist: Path) -> None:
    root = dist.resolve()
    index = root / "index.html"

    @app.get("/{full_path:path}", include_in_schema=False)
    def spa(full_path: str) -> FileResponse:
        if full_path == "api" or full_path.startswith("api/"):
            raise StarletteHTTPException(status_code=404, detail="Not found")
        candidate = (root / full_path).resolve()
        if full_path and candidate.is_file() and candidate.is_relative_to(root):
            return FileResponse(candidate)
        return FileResponse(index)


def create_app(settings: Settings | None = None, clock: Clock | None = None) -> FastAPI:
    settings = settings or load_settings()

    @asynccontextmanager
    async def lifespan(_: FastAPI) -> AsyncIterator[None]:
        configure_logging()
        conn = connect(settings.db_path)
        try:
            applied = apply_migrations(conn)
        finally:
            conn.close()
        log.info("startup complete", extra={"migrations_applied": len(applied)})
        yield

    app = FastAPI(title="OnboardX", version="0.1.0", lifespan=lifespan)
    app.state.settings = settings
    app.state.clock = clock or _utc_now
    app.middleware("http")(correlation_id_middleware)
    install_error_handlers(app)
    for module in (public, cases, staff, admin):
        app.include_router(module.router)
    if (settings.frontend_dist / "index.html").is_file():
        _serve_frontend(app, settings.frontend_dist)
    return app


app = create_app()
