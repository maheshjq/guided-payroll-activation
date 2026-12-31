"""Shared repository helpers. Repositories do SQLite access only, no business rules."""

import json
import sqlite3
from typing import Any


class Repository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def _one(self, sql: str, params: tuple[Any, ...] = ()) -> dict[str, Any] | None:
        row = self.conn.execute(sql, params).fetchone()
        return dict(row) if row is not None else None

    def _all(self, sql: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
        return [dict(row) for row in self.conn.execute(sql, params).fetchall()]

    def _insert(self, sql: str, params: tuple[Any, ...]) -> int:
        cursor = self.conn.execute(sql, params)
        return int(cursor.lastrowid or 0)


def dumps(value: Any) -> str:
    return json.dumps(value, sort_keys=True)


def loads(value: str | None) -> Any:
    return json.loads(value) if value else None
