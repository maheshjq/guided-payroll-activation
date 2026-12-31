"""Structured JSON logging with correlation ID, case ID and PII masking (NFR-03, NFR-06)."""

import json
import logging
import re
import sys
from contextvars import ContextVar
from datetime import UTC, datetime
from typing import Any

correlation_id_var: ContextVar[str | None] = ContextVar("correlation_id", default=None)
case_id_var: ContextVar[str | None] = ContextVar("case_id", default=None)

MASK = "***"
PII_FIELDS = frozenset(
    {
        "full_name", "name", "email", "phone", "date_of_birth", "pan", "aadhaar",
        "income_band", "occupation_category", "password", "prospect",
    }
)
_INCOME_OCCUPATION = (
    "BELOW_3L", "3L_TO_10L", "10L_TO_25L", "ABOVE_25L",
    "SALARIED", "SELF_EMPLOYED", "STUDENT", "RETIRED", "CASH_INTENSIVE_BUSINESS",
)
_PATTERNS = [
    re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),  # email
    re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b"),  # PAN-like
    re.compile(r"\b\d{4}\s\d{4}\s\d{4}\b"),  # Aadhaar-like, spaced
    re.compile(r"\b\d{12}\b"),  # Aadhaar-like
    re.compile(r"(?<![\w-])\+?\d{10,15}\b"),  # phone
    re.compile(r"(?<![A-Z_])(?:" + "|".join(re.escape(v) for v in _INCOME_OCCUPATION) + r")(?![A-Z_])"),
    re.compile(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,3}\b"),  # personal names (Title Case word runs)
]
_STANDARD_ATTRS = frozenset(vars(logging.makeLogRecord({}))) | {"message", "asctime", "taskName"}


def mask_text(text: str) -> str:
    for pattern in _PATTERNS:
        text = pattern.sub(MASK, text)
    return text


def _mask_value(key: str, value: Any) -> Any:
    if key in PII_FIELDS:
        return MASK
    if isinstance(value, str):
        return mask_text(value)
    return value


class PiiMaskingFilter(logging.Filter):
    """Rewrites the record so that neither the message nor extras carry plaintext PII."""

    def filter(self, record: logging.LogRecord) -> bool:
        record.msg = mask_text(record.getMessage())
        record.args = None
        for key, value in list(vars(record).items()):
            if key not in _STANDARD_ATTRS:
                setattr(record, key, _mask_value(key, value))
        return True


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "ts": datetime.fromtimestamp(record.created, UTC).strftime("%Y-%m-%dT%H:%M:%S.%fZ"),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "correlation_id": correlation_id_var.get(),
            "case_id": case_id_var.get(),
        }
        for key, value in vars(record).items():
            if key not in _STANDARD_ATTRS:
                payload[key] = value
        if record.exc_info:
            payload["exception"] = mask_text(self.formatException(record.exc_info))
        return json.dumps(payload, default=str)


class StderrHandler(logging.StreamHandler):  # type: ignore[type-arg]
    """Writes to whatever sys.stderr is at emit time (so redirection and capture work)."""

    def __init__(self) -> None:
        super().__init__()

    @property  # type: ignore[override]
    def stream(self):  # noqa: ANN201
        return sys.stderr

    @stream.setter
    def stream(self, _value) -> None:  # noqa: ANN001
        pass


def configure_logging(level: int = logging.INFO) -> None:
    handler = StderrHandler()
    handler.addFilter(PiiMaskingFilter())
    handler.setFormatter(JsonFormatter())
    root = logging.getLogger("onboardx")
    root.handlers = [handler]
    root.setLevel(level)
    root.propagate = False
