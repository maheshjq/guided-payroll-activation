"""Runtime settings from environment variables."""

import os
from dataclasses import dataclass
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[3]
PROJECT_DIR = BACKEND_DIR.parent


@dataclass(frozen=True)
class Settings:
    db_path: Path
    frontend_dist: Path


def load_settings() -> Settings:
    return Settings(
        db_path=Path(os.environ.get("ONBOARDX_DB", str(BACKEND_DIR / "data" / "onboardx.db"))),
        frontend_dist=Path(os.environ.get("ONBOARDX_FRONTEND_DIST", str(PROJECT_DIR / "frontend" / "dist"))),
    )
