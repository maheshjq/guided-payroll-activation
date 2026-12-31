"""Documents and document reviews. Both insert-only (NFR-02); status derives from the latest review."""

from typing import Any

from onboardx.repositories.base import Repository, dumps, loads

_DOCUMENT_VIEW = """
SELECT d.*,
       COALESCE(r.decision, 'UPLOADED') AS status,
       r.reason_code AS rejection_reason
FROM documents d
LEFT JOIN document_reviews r
       ON r.id = (SELECT MAX(id) FROM document_reviews WHERE document_id = d.document_id)
"""


def _shape(row: dict[str, Any]) -> dict[str, Any]:
    row["recognised"] = bool(row["recognised"])
    row["flags"] = loads(row.pop("flags_json")) or []
    return row


class DocumentRepository(Repository):
    def insert(
        self,
        case_id: str,
        checklist_item: str,
        filename: str,
        size_bytes: int,
        sha256: str,
        document_type: str,
        recognised: bool,
        confidence_bp: int,
        flags: list[str],
        at: str,
    ) -> int:
        return self._insert(
            "INSERT INTO documents (case_id, checklist_item, filename, size_bytes, sha256, document_type,"
            " recognised, confidence_bp, flags_json, uploaded_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (case_id, checklist_item, filename, size_bytes, sha256, document_type, int(recognised),
             confidence_bp, dumps(list(flags)), at),
        )

    def get(self, document_id: int) -> dict[str, Any] | None:
        row = self._one(_DOCUMENT_VIEW + " WHERE d.document_id = ?", (document_id,))
        return _shape(row) if row else None

    def list_for_case(self, case_id: str) -> list[dict[str, Any]]:
        return [_shape(r) for r in self._all(_DOCUMENT_VIEW + " WHERE d.case_id = ? ORDER BY d.document_id", (case_id,))]


class DocumentReviewRepository(Repository):
    def insert(self, document_id: int, decision: str, reason_code: str | None, actor: str, at: str) -> int:
        return self._insert(
            "INSERT INTO document_reviews (document_id, decision, reason_code, actor, reviewed_at)"
            " VALUES (?, ?, ?, ?, ?)",
            (document_id, decision, reason_code, actor, at),
        )

    def rejection_reasons(self) -> list[str]:
        rows = self.conn.execute("SELECT reason_code FROM document_reviews WHERE decision = 'REJECTED' ORDER BY id")
        return [r[0] for r in rows]
