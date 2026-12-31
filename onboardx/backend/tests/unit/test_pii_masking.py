"""PII masking filter and JSON log lines (NFR-03, NFR-06)."""

import io
import json
import logging

import pytest

from onboardx.infra.logging_setup import (
    JsonFormatter,
    PiiMaskingFilter,
    case_id_var,
    correlation_id_var,
    mask_text,
)


def capture():
    stream = io.StringIO()
    handler = logging.StreamHandler(stream)
    handler.addFilter(PiiMaskingFilter())
    handler.setFormatter(JsonFormatter())
    logger = logging.getLogger("onboardx.test.masking")
    logger.handlers = [handler]
    logger.propagate = False
    logger.setLevel(logging.INFO)
    return logger, stream


@pytest.mark.parametrize(
    "secret",
    ["asha.test@example.test", "+919800000001", "9800000001", "ABCDE1234F", "123412341234", "1234 1234 1234"],
)
def test_contact_and_identity_numbers_are_masked(secret):
    assert secret not in mask_text(f"value={secret} end")


def test_names_are_masked():
    masked = mask_text("registered lead for Asha Test Kumar today")
    assert "Asha" not in masked and "Kumar" not in masked
    assert "registered lead for" in masked


def test_income_and_occupation_values_are_masked():
    masked = mask_text("band 3L_TO_10L occupation CASH_INTENSIVE_BUSINESS")
    assert "3L_TO_10L" not in masked
    assert "CASH_INTENSIVE_BUSINESS" not in masked


def test_case_ids_and_counts_are_kept():
    assert mask_text("case OBX-000001 screened hits=2") == "case OBX-000001 screened hits=2"


def test_json_line_has_correlation_and_case_id_and_masks_extras():
    logger, stream = capture()
    token_c = correlation_id_var.set("corr-123")
    token_k = case_id_var.set("OBX-000007")
    try:
        logger.info(
            "lead registered email=%s",
            "asha@example.test",
            extra={"full_name": "Asha Kumar", "income_band": "BELOW_3L", "occupation_category": "STUDENT", "hits": 0},
        )
    finally:
        correlation_id_var.reset(token_c)
        case_id_var.reset(token_k)
    line = json.loads(stream.getvalue().strip())
    assert line["correlation_id"] == "corr-123"
    assert line["case_id"] == "OBX-000007"
    assert line["level"] == "INFO"
    assert "asha@example.test" not in line["message"]
    assert line["full_name"] == "***"
    assert line["income_band"] == "***"
    assert line["occupation_category"] == "***"
    assert line["hits"] == 0
    assert "Asha" not in stream.getvalue()


def test_extra_case_id_overrides_context():
    logger, stream = capture()
    logger.info("decision recorded", extra={"case_id": "OBX-000002"})
    line = json.loads(stream.getvalue().strip())
    assert line["case_id"] == "OBX-000002"
    assert line["correlation_id"] is None
