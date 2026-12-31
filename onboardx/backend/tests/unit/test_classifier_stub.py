"""Deterministic document classification stub (AC-03)."""

import pytest

from onboardx.domain.classifier_stub import FIXTURES, classify, normalise_filename


@pytest.mark.ac("AC-03")
def test_ac03_pan_card_as_id_proof_is_recognised_without_flags():
    result = classify("pan_card.pdf", "ID_PROOF")
    assert result.document_type == "PAN_CARD"
    assert result.recognised is True
    assert result.confidence_bp == 9800
    assert result.flags == ()


@pytest.mark.ac("AC-03")
def test_ac03_unknown_file_is_unrecognised():
    result = classify("holiday_photo.png", "PHOTOGRAPH")
    assert result.document_type == "UNRECOGNISED"
    assert result.recognised is False
    assert result.confidence_bp == 0
    assert result.flags == ("UNRECOGNISED_DOCUMENT",)


@pytest.mark.ac("AC-03")
def test_ac03_photograph_as_id_proof_is_a_type_mismatch():
    result = classify("photograph.jpg", "ID_PROOF")
    assert result.recognised is True
    assert result.flags == ("DOCUMENT_TYPE_MISMATCH",)


@pytest.mark.ac("AC-03")
def test_ac03_blurry_aadhaar_is_ambiguous():
    result = classify("blurry_aadhaar.jpg", "ID_PROOF")
    assert result.document_type == "AADHAAR"
    assert result.confidence_bp == 6200
    assert result.flags == ("AMBIGUOUS_CLASSIFICATION",)


def test_filename_is_normalised_before_lookup():
    assert normalise_filename("C:\\scans\\PAN_CARD.PDF") == "pan_card.pdf"
    assert normalise_filename("/tmp/x/Passport.pdf") == "passport.pdf"
    assert classify("Uploads/PAN_Card.pdf", "ID_PROOF").document_type == "PAN_CARD"


def test_fixture_table_has_eight_integer_entries():
    assert len(FIXTURES) == 8
    for doc_type, confidence in FIXTURES.values():
        assert isinstance(confidence, int)
        assert 0 <= confidence <= 10000


def test_ambiguity_threshold_boundary():
    # 9300 is above 8000: overseas proof used as an accepted item is clean.
    assert classify("overseas_address_proof.pdf", "OVERSEAS_ADDRESS_PROOF").flags == ()
    # Mismatch and ambiguity can both apply.
    assert classify("blurry_aadhaar.jpg", "PHOTOGRAPH").flags == (
        "DOCUMENT_TYPE_MISMATCH",
        "AMBIGUOUS_CLASSIFICATION",
    )
