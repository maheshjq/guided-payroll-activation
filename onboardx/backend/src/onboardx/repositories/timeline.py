"""Case timeline events and analyst queries (both insert-only)."""

from typing import Any

from onboardx.repositories.base import Repository


class TimelineRepository(Repository):
    def insert(
        self,
        case_id: str,
        event: str,
        from_state: str | None,
        to_state: str | None,
        actor: str,
        detail: str | None,
        at: str,
    ) -> int:
        return self._insert(
            "INSERT INTO timeline_events (case_id, event, from_state, to_state, actor, detail, at)"
            " VALUES (?, ?, ?, ?, ?, ?, ?)",
            (case_id, event, from_state, to_state, actor, detail, at),
        )

    def list_for_case(self, case_id: str) -> list[dict[str, Any]]:
        return self._all("SELECT * FROM timeline_events WHERE case_id = ? ORDER BY id", (case_id,))

    def list_transitions(self) -> list[dict[str, Any]]:
        """Every creation and state-change event, in insertion order."""
        return self._all(
            "SELECT case_id, from_state, to_state, at FROM timeline_events"
            " WHERE event IN ('CASE_CREATED', 'STATE_CHANGED') ORDER BY id"
        )


class QueryRepository(Repository):
    def insert(self, case_id: str, actor: str, message: str, at: str) -> int:
        return self._insert(
            "INSERT INTO queries (case_id, actor, message, created_at) VALUES (?, ?, ?, ?)",
            (case_id, actor, message, at),
        )
