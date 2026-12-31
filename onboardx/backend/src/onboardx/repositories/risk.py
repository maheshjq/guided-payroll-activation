"""Risk classifications and risk-band override audit records (both insert-only)."""

from typing import Any

from onboardx.repositories.base import Repository, dumps, loads


class RiskClassificationRepository(Repository):
    def insert(
        self, case_id: str, rule_version: str, age_years: int, breakdown: dict[str, int], score: int, band: str, at: str
    ) -> int:
        return self._insert(
            "INSERT INTO risk_classifications (case_id, rule_version, age_years, breakdown_json, score, band,"
            " classified_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (case_id, rule_version, age_years, dumps(breakdown), score, band, at),
        )

    def get(self, case_id: str) -> dict[str, Any] | None:
        row = self._one("SELECT * FROM risk_classifications WHERE case_id = ?", (case_id,))
        if row:
            row["breakdown"] = loads(row.pop("breakdown_json"))
        return row


class BandOverrideRepository(Repository):
    def insert(
        self, case_id: str, actor: str, previous_band: str, new_band: str, reason_code: str, comment: str, at: str
    ) -> int:
        return self._insert(
            "INSERT INTO risk_band_overrides (case_id, actor, previous_band, new_band, reason_code, comment,"
            " created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (case_id, actor, previous_band, new_band, reason_code, comment, at),
        )

    def list_for_case(self, case_id: str) -> list[dict[str, Any]]:
        return self._all("SELECT * FROM risk_band_overrides WHERE case_id = ? ORDER BY id", (case_id,))
