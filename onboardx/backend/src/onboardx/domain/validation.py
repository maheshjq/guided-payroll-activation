"""Lead field validation (lead-capture_spec.md)."""

import re
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import date
from typing import Any

from onboardx.domain.errors import ValidationError

PRODUCTS = ("SAVINGS", "CURRENT", "NRE")
INCOME_BANDS = ("BELOW_3L", "3L_TO_10L", "10L_TO_25L", "ABOVE_25L")
OCCUPATION_CATEGORIES = ("SALARIED", "SELF_EMPLOYED", "STUDENT", "RETIRED", "CASH_INTENSIVE_BUSINESS")
GEOGRAPHIES = ("DOMESTIC_METRO", "DOMESTIC_NON_METRO", "DOMESTIC_HIGH_RISK", "FATF_GREY_LIST", "FATF_BLACK_LIST")

_PHONE = re.compile(r"^\+?\d{10,15}$")
_ENUMS: dict[str, tuple[str, ...]] = {
    "product": PRODUCTS,
    "income_band": INCOME_BANDS,
    "occupation_category": OCCUPATION_CATEGORIES,
    "geography": GEOGRAPHIES,
}


@dataclass(frozen=True)
class LeadDetails:
    full_name: str
    email: str
    phone: str
    date_of_birth: date
    product: str
    income_band: str
    occupation_category: str
    geography: str


def _valid_email(value: str) -> bool:
    if value.count("@") != 1:
        return False
    local, domain = value.split("@")
    if not local or "." not in domain:
        return False
    return all(part for part in domain.split("."))


def _text(data: Mapping[str, Any], key: str) -> str:
    value = data.get(key)
    return value.strip() if isinstance(value, str) else ""


def validate_lead(data: Mapping[str, Any], today: date) -> LeadDetails:
    """Return parsed lead details or raise ValidationError listing every bad field."""
    errors: dict[str, str] = {}
    name = _text(data, "full_name")
    if not 2 <= len(name) <= 100:
        errors["full_name"] = "must be 2 to 100 characters"
    email = _text(data, "email")
    if not _valid_email(email):
        errors["email"] = "must contain one @ and a dot in the domain"
    phone = _text(data, "phone")
    if not _PHONE.match(phone):
        errors["phone"] = "must be 10 to 15 digits with an optional leading +"
    dob: date | None = None
    try:
        dob = date.fromisoformat(_text(data, "date_of_birth"))
    except ValueError:
        errors["date_of_birth"] = "must be an ISO date (YYYY-MM-DD)"
    if dob is not None and dob >= today:
        errors["date_of_birth"] = "must be in the past"
    for key, allowed in _ENUMS.items():
        if _text(data, key) not in allowed:
            errors[key] = "must be one of " + ", ".join(allowed)
    if errors or dob is None:
        raise ValidationError("Lead details are invalid", {"fields": errors})
    return LeadDetails(
        full_name=name,
        email=email,
        phone=phone,
        date_of_birth=dob,
        product=_text(data, "product"),
        income_band=_text(data, "income_band"),
        occupation_category=_text(data, "occupation_category"),
        geography=_text(data, "geography"),
    )
