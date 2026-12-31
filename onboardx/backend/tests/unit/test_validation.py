"""Lead field validation (AC-01, lead-capture_spec.md)."""

from datetime import date

import pytest

from onboardx.domain.errors import ValidationError
from onboardx.domain.validation import validate_lead

TODAY = date(2026, 6, 1)


def lead(**overrides):
    data = {
        "full_name": "Asha Test Kumar",
        "email": "asha@example.test",
        "phone": "+919800000001",
        "date_of_birth": "1996-05-01",
        "product": "SAVINGS",
        "income_band": "3L_TO_10L",
        "occupation_category": "SALARIED",
        "geography": "DOMESTIC_METRO",
    }
    data.update(overrides)
    return data


def field_errors(data):
    with pytest.raises(ValidationError) as exc:
        validate_lead(data, TODAY)
    return exc.value.details["fields"]


@pytest.mark.ac("AC-01")
def test_ac01_valid_lead_is_parsed():
    result = validate_lead(lead(), TODAY)
    assert result.product == "SAVINGS"
    assert result.date_of_birth == date(1996, 5, 1)
    assert result.full_name == "Asha Test Kumar"


@pytest.mark.ac("AC-01")
def test_ac01_unknown_product_is_rejected():
    assert "product" in field_errors(lead(product="GOLD"))


@pytest.mark.parametrize("name", ["A", "x" * 101, "  "])
def test_name_length_bounds(name):
    assert "full_name" in field_errors(lead(full_name=name))


def test_name_boundaries_accepted():
    validate_lead(lead(full_name="Al"), TODAY)
    validate_lead(lead(full_name="x" * 100), TODAY)


@pytest.mark.parametrize("email", ["no-at.example", "a@@b.test", "a@nodot", "a@b."])
def test_invalid_email(email):
    assert "email" in field_errors(lead(email=email))


@pytest.mark.parametrize("phone", ["12345", "+12-3456789012", "1" * 16, "++919800000001"])
def test_invalid_phone(phone):
    assert "phone" in field_errors(lead(phone=phone))


@pytest.mark.parametrize("phone", ["9800000001", "+919800000001", "1" * 15])
def test_valid_phone(phone):
    validate_lead(lead(phone=phone), TODAY)


@pytest.mark.parametrize("dob", ["2026-06-01", "2027-01-01", "not-a-date", ""])
def test_date_of_birth_must_be_a_past_iso_date(dob):
    assert "date_of_birth" in field_errors(lead(date_of_birth=dob))


@pytest.mark.parametrize("field", ["income_band", "occupation_category", "geography"])
def test_enumerated_fields_are_checked(field):
    assert field in field_errors(lead(**{field: "UNKNOWN"}))


def test_missing_fields_are_all_reported():
    errors = field_errors({})
    assert set(errors) == {
        "full_name", "email", "phone", "date_of_birth",
        "product", "income_band", "occupation_category", "geography",
    }
