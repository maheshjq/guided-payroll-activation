"""Safe error model for AI-assisted UISpec generation.

Newly written under ref-raa-demo GOV-001 AUTH-068 (HRD-054 D-54-3).

Every failure maps to one fixed category with a fixed HTTP status, a fixed
error slug and a fixed message. Error bodies never contain a credential, a
provider response body, prompt text, raw model output or a stack trace.
For layout and completeness rejections the only detail is a list of
"[rule] path" strings produced by the application's own validators.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class ErrorCategory:
    status: int
    slug: str
    message: str


CATEGORIES: dict[str, ErrorCategory] = {
    "provider_unavailable": ErrorCategory(503, "provider_unavailable", "the model provider is unavailable"),
    "authentication_failed": ErrorCategory(502, "provider_authentication_failed", "the model provider rejected the backend credentials"),
    "rate_limited": ErrorCategory(503, "provider_rate_limited", "the model provider is rate limiting requests"),
    "timeout": ErrorCategory(504, "provider_timeout", "the model provider did not respond in time"),
    "invalid_response": ErrorCategory(502, "invalid_model_response", "the model response was empty, too large or not text"),
    "invalid_json": ErrorCategory(422, "invalid_json", "the model response was not a single strict JSON object"),
    "layout_rejected": ErrorCategory(422, "layout_rejected", "the proposed layout failed validation"),
    "completeness_rejected": ErrorCategory(422, "completeness_rejected", "the proposed layout omits or repeats mandatory content"),
    "configuration_error": ErrorCategory(503, "generation_unavailable", "model generation is not configured"),
}


class GenerationError(Exception):
    """A safe, categorised failure. ``details`` holds "[rule] path" strings only."""

    def __init__(self, category: str, details: Sequence[str] = ()) -> None:
        if category not in CATEGORIES:
            category = "invalid_response"
        self.category = category
        self.details = tuple(details)
        super().__init__(CATEGORIES[category].message)

    @property
    def status(self) -> int:
        return CATEGORIES[self.category].status

    def body(self) -> dict:
        info = CATEGORIES[self.category]
        detail: object = list(self.details) if self.details else info.message
        return {"error": info.slug, "detail": detail}
