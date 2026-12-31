"""Checklist items, accepted types and the satisfaction rule (AC-02)."""

import pytest

from onboardx.domain.checklist import (
    ACCEPTED_TYPES,
    DEFAULT_CHECKLISTS,
    DocumentSnapshot,
    assert_complete,
    item_satisfied,
    missing_items,
)
from onboardx.domain.errors import ChecklistIncompleteError


def doc(item, doc_type, recognised=True, status="UPLOADED", flags=()):
    return DocumentSnapshot(item, doc_type, recognised, status, tuple(flags))


def test_default_checklists_match_app_spec():
    assert DEFAULT_CHECKLISTS["SAVINGS"] == ("ID_PROOF", "ADDRESS_PROOF", "PHOTOGRAPH")
    assert DEFAULT_CHECKLISTS["CURRENT"] == ("ID_PROOF", "ADDRESS_PROOF", "PHOTOGRAPH", "BUSINESS_PROOF")


@pytest.mark.ac("AC-02")
def test_ac02_nre_checklist_has_passport_and_overseas_address():
    assert "PASSPORT" in DEFAULT_CHECKLISTS["NRE"]
    assert "OVERSEAS_ADDRESS_PROOF" in DEFAULT_CHECKLISTS["NRE"]


def test_accepted_types_table():
    assert ACCEPTED_TYPES["ID_PROOF"] == ("PAN_CARD", "AADHAAR", "PASSPORT")
    assert ACCEPTED_TYPES["ADDRESS_PROOF"] == ("AADHAAR", "UTILITY_BILL", "PASSPORT")
    assert ACCEPTED_TYPES["OVERSEAS_ADDRESS_PROOF"] == ("OVERSEAS_ADDRESS_PROOF", "UTILITY_BILL")


def test_item_without_document_is_not_satisfied():
    assert not item_satisfied("PHOTOGRAPH", None)


def test_recognised_accepted_document_satisfies_item():
    assert item_satisfied("ID_PROOF", doc("ID_PROOF", "PAN_CARD"))
    assert item_satisfied("ID_PROOF", doc("ID_PROOF", "PAN_CARD", status="VERIFIED"))


def test_ambiguous_document_still_satisfies_item():
    assert item_satisfied("ID_PROOF", doc("ID_PROOF", "AADHAAR", flags=["AMBIGUOUS_CLASSIFICATION"]))


def test_unrecognised_wrong_type_or_rejected_documents_do_not_satisfy():
    assert not item_satisfied("ID_PROOF", doc("ID_PROOF", "UNRECOGNISED", recognised=False))
    assert not item_satisfied("ID_PROOF", doc("ID_PROOF", "PHOTOGRAPH"))
    assert not item_satisfied("ID_PROOF", doc("ID_PROOF", "PAN_CARD", status="REJECTED"))


@pytest.mark.ac("AC-02")
def test_ac02_missing_photograph_is_listed():
    latest = {
        "ID_PROOF": doc("ID_PROOF", "PAN_CARD"),
        "ADDRESS_PROOF": doc("ADDRESS_PROOF", "UTILITY_BILL"),
    }
    items = DEFAULT_CHECKLISTS["SAVINGS"]
    assert missing_items(items, latest) == ["PHOTOGRAPH"]
    with pytest.raises(ChecklistIncompleteError) as exc:
        assert_complete(items, latest)
    assert exc.value.details["missing_items"] == ["PHOTOGRAPH"]


def test_complete_checklist_passes():
    latest = {
        "ID_PROOF": doc("ID_PROOF", "PASSPORT"),
        "ADDRESS_PROOF": doc("ADDRESS_PROOF", "AADHAAR"),
        "PHOTOGRAPH": doc("PHOTOGRAPH", "PHOTOGRAPH"),
    }
    assert_complete(DEFAULT_CHECKLISTS["SAVINGS"], latest)
