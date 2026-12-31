"""Deterministic document classification stub (document-classification-stub_spec.md)."""

from dataclasses import dataclass

from onboardx.domain.checklist import is_accepted

UNRECOGNISED = "UNRECOGNISED"
FLAG_UNRECOGNISED = "UNRECOGNISED_DOCUMENT"
FLAG_MISMATCH = "DOCUMENT_TYPE_MISMATCH"
FLAG_AMBIGUOUS = "AMBIGUOUS_CLASSIFICATION"
AMBIGUOUS_BELOW_BP = 8000

# filename -> (document type, confidence in basis points 0..10000)
FIXTURES: dict[str, tuple[str, int]] = {
    "pan_card.pdf": ("PAN_CARD", 9800),
    "aadhaar_card.pdf": ("AADHAAR", 9700),
    "passport.pdf": ("PASSPORT", 9900),
    "utility_bill.pdf": ("UTILITY_BILL", 9500),
    "photograph.jpg": ("PHOTOGRAPH", 9600),
    "business_registration.pdf": ("BUSINESS_REGISTRATION", 9400),
    "overseas_address_proof.pdf": ("OVERSEAS_ADDRESS_PROOF", 9300),
    "blurry_aadhaar.jpg": ("AADHAAR", 6200),
}


@dataclass(frozen=True)
class ClassificationResult:
    document_type: str
    recognised: bool
    confidence_bp: int
    flags: tuple[str, ...]


def normalise_filename(filename: str) -> str:
    """Lower case with any directory part (POSIX or Windows) removed."""
    return filename.replace("\\", "/").rsplit("/", 1)[-1].strip().lower()


def classify(filename: str, checklist_item: str) -> ClassificationResult:
    fixture = FIXTURES.get(normalise_filename(filename))
    if fixture is None:
        return ClassificationResult(UNRECOGNISED, False, 0, (FLAG_UNRECOGNISED,))
    document_type, confidence_bp = fixture
    flags: list[str] = []
    if not is_accepted(checklist_item, document_type):
        flags.append(FLAG_MISMATCH)
    if confidence_bp < AMBIGUOUS_BELOW_BP:
        flags.append(FLAG_AMBIGUOUS)
    return ClassificationResult(document_type, True, confidence_bp, tuple(flags))
