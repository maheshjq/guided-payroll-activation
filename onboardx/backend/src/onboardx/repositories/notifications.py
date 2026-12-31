"""Notification outbox (insert-only). Rows hold no PII beyond the case_id."""

from typing import Any

from onboardx.repositories.base import Repository


class NotificationRepository(Repository):
    def insert(self, case_id: str, channel: str, template: str, state: str, at: str) -> int:
        return self._insert(
            "INSERT INTO notifications (case_id, channel, template, state, created_at) VALUES (?, ?, ?, ?, ?)",
            (case_id, channel, template, state, at),
        )

    def list_for_case(self, case_id: str) -> list[dict[str, Any]]:
        return self._all(
            "SELECT channel, template, state, created_at FROM notifications WHERE case_id = ? ORDER BY id", (case_id,)
        )
