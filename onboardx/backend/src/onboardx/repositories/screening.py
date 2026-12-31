"""Screening results (insert-only)."""

from typing import Any

from onboardx.repositories.base import Repository, dumps, loads


class ScreeningRepository(Repository):
    def insert(self, case_id: str, watchlist_size: int, hits: list[dict[str, str]], at: str) -> int:
        return self._insert(
            "INSERT INTO screening_results (case_id, watchlist_size, hits_json, screened_at) VALUES (?, ?, ?, ?)",
            (case_id, watchlist_size, dumps(hits), at),
        )

    def latest(self, case_id: str) -> dict[str, Any] | None:
        row = self._one("SELECT * FROM screening_results WHERE case_id = ? ORDER BY id DESC LIMIT 1", (case_id,))
        if row:
            row["hits"] = loads(row.pop("hits_json")) or []
        return row
