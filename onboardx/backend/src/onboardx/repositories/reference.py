"""Reference data: versioned checklists and the watchlist. Insert-only."""

from typing import Any

from onboardx.repositories.base import Repository


class ChecklistRepository(Repository):
    def _with_items(self, row: dict[str, Any] | None) -> dict[str, Any] | None:
        if row is None:
            return None
        items = self.conn.execute(
            "SELECT item FROM checklist_items WHERE checklist_version_id = ? ORDER BY position", (row["id"],)
        )
        row["items"] = [r[0] for r in items]
        return row

    def current_version(self, product: str) -> dict[str, Any] | None:
        return self._with_items(
            self._one("SELECT * FROM checklist_versions WHERE product = ? ORDER BY version DESC LIMIT 1", (product,))
        )

    def get_version(self, version_id: int) -> dict[str, Any] | None:
        return self._with_items(self._one("SELECT * FROM checklist_versions WHERE id = ?", (version_id,)))

    def list_versions(self) -> list[dict[str, Any]]:
        rows = self._all("SELECT * FROM checklist_versions ORDER BY product, version")
        return [r for r in (self._with_items(row) for row in rows) if r is not None]

    def create_version(self, product: str, items: list[str], at: str) -> dict[str, Any]:
        version = self.conn.execute(
            "SELECT COALESCE(MAX(version), 0) + 1 FROM checklist_versions WHERE product = ?", (product,)
        ).fetchone()[0]
        version_id = self._insert(
            "INSERT INTO checklist_versions (product, version, created_at) VALUES (?, ?, ?)", (product, version, at)
        )
        for position, item in enumerate(items, start=1):
            self._insert(
                "INSERT INTO checklist_items (checklist_version_id, position, item) VALUES (?, ?, ?)",
                (version_id, position, item),
            )
        created = self.get_version(version_id)
        assert created is not None
        return created


class WatchlistRepository(Repository):
    def list(self) -> list[dict[str, Any]]:
        return self._all("SELECT * FROM watchlist_entries ORDER BY entry_id")

    def add(self, full_name: str, list_type: str, source: str, at: str) -> dict[str, Any]:
        count = self.conn.execute("SELECT COUNT(*) FROM watchlist_entries").fetchone()[0]
        entry_id = f"WL-{count + 1:04d}"
        self._insert(
            "INSERT INTO watchlist_entries (entry_id, full_name, list_type, source, added_at) VALUES (?, ?, ?, ?, ?)",
            (entry_id, full_name, list_type, source, at),
        )
        return {"entry_id": entry_id, "full_name": full_name, "list_type": list_type, "source": source, "added_at": at}
