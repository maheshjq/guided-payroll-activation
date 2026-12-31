"""Append-only SQL migration runner (NFR-05).

Each applied file's SHA-256 is recorded. If an applied file has changed or disappeared,
the runner raises MigrationIntegrityError and the application refuses to start.
"""

import hashlib
import sqlite3
from datetime import UTC, datetime
from pathlib import Path

MIGRATIONS_DIR = Path(__file__).resolve().parents[3] / "migrations"

_BOOTSTRAP = """
CREATE TABLE IF NOT EXISTS schema_migrations (
    filename   TEXT PRIMARY KEY,
    sha256     TEXT NOT NULL,
    applied_at TEXT NOT NULL
);
CREATE TRIGGER IF NOT EXISTS schema_migrations_no_update BEFORE UPDATE ON schema_migrations
BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: schema_migrations'); END;
CREATE TRIGGER IF NOT EXISTS schema_migrations_no_delete BEFORE DELETE ON schema_migrations
BEGIN SELECT RAISE(ABORT, 'APPEND_ONLY: schema_migrations'); END;
"""


class MigrationIntegrityError(RuntimeError):
    """An applied migration was changed or removed."""


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def apply_migrations(conn: sqlite3.Connection, directory: Path = MIGRATIONS_DIR) -> list[str]:
    """Verify applied migrations, then apply new ones in filename order. Returns names applied."""
    conn.executescript(_BOOTSTRAP)
    files = {p.name: p for p in sorted(Path(directory).glob("*.sql"))}
    applied = {row[0]: row[1] for row in conn.execute("SELECT filename, sha256 FROM schema_migrations")}
    for name, recorded in applied.items():
        if name not in files:
            raise MigrationIntegrityError(f"Applied migration {name} is missing")
        if _sha256(files[name]) != recorded:
            raise MigrationIntegrityError(f"Applied migration {name} has changed since it was applied")
    newly_applied = []
    for name, path in files.items():
        if name in applied:
            continue
        sql = path.read_text(encoding="utf-8")
        now = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        conn.executescript(
            "BEGIN;\n" + sql + "\nINSERT INTO schema_migrations (filename, sha256, applied_at) "
            f"VALUES ('{name}', '{_sha256(path)}', '{now}');\nCOMMIT;"
        )
        newly_applied.append(name)
    return newly_applied
