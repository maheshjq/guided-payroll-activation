// Allowed values from the feature specs. Synthetic data only.

export const PRODUCTS = ['SAVINGS', 'CURRENT', 'NRE'] as const;
export const INCOME_BANDS = ['BELOW_3L', '3L_TO_10L', '10L_TO_25L', 'ABOVE_25L'] as const;
export const OCCUPATION_CATEGORIES = ['SALARIED', 'SELF_EMPLOYED', 'STUDENT', 'RETIRED', 'CASH_INTENSIVE_BUSINESS'] as const;
export const GEOGRAPHIES = [
  'DOMESTIC_METRO',
  'DOMESTIC_NON_METRO',
  'DOMESTIC_HIGH_RISK',
  'FATF_GREY_LIST',
  'FATF_BLACK_LIST',
] as const;

export const CASE_STATES = [
  'INITIATED',
  'DOCS_SUBMITTED',
  'SCREENED',
  'CLASSIFIED',
  'MANUAL_REVIEW',
  'APPROVED',
  'REJECTED',
] as const;

export const WORKBENCH_STATES = ['DOCS_SUBMITTED', 'SCREENED', 'CLASSIFIED', 'MANUAL_REVIEW'] as const;

export const DOCUMENT_REJECTION_REASONS = ['DOC_ILLEGIBLE', 'DOC_EXPIRED', 'DOC_MISMATCH', 'DOC_INCOMPLETE'] as const;
export const OVERRIDE_REASON_CODES = [
  'CLEARED_FALSE_POSITIVE',
  'RISK_ACCEPTED_EDD',
  'CONFIRMED_WATCHLIST_MATCH',
  'INSUFFICIENT_DOCUMENTATION',
  'POLICY_DECLINE',
] as const;
export const RISK_BANDS = ['LOW', 'MEDIUM', 'HIGH'] as const;
export const STAFF_ROLES = ['KYC_ANALYST', 'COMPLIANCE_OFFICER', 'ADMIN'] as const;
export const LIST_TYPES = ['SANCTIONS', 'PEP'] as const;
export const CHECKLIST_ITEMS = [
  'ID_PROOF',
  'ADDRESS_PROOF',
  'PHOTOGRAPH',
  'BUSINESS_PROOF',
  'PASSPORT',
  'OVERSEAS_ADDRESS_PROOF',
] as const;

export const COMMENT_MIN = 10;
export const COMMENT_MAX = 500;
export const QUERY_MAX = 500;

/** Fixture files known to the classifier stub (document-classification-stub_spec.md). */
export const SAMPLE_DOCUMENTS = [
  { filename: 'pan_card.pdf', documentType: 'PAN_CARD', confidenceBp: 9800 },
  { filename: 'aadhaar_card.pdf', documentType: 'AADHAAR', confidenceBp: 9700 },
  { filename: 'passport.pdf', documentType: 'PASSPORT', confidenceBp: 9900 },
  { filename: 'utility_bill.pdf', documentType: 'UTILITY_BILL', confidenceBp: 9500 },
  { filename: 'photograph.jpg', documentType: 'PHOTOGRAPH', confidenceBp: 9600 },
  { filename: 'business_registration.pdf', documentType: 'BUSINESS_REGISTRATION', confidenceBp: 9400 },
  { filename: 'overseas_address_proof.pdf', documentType: 'OVERSEAS_ADDRESS_PROOF', confidenceBp: 9300 },
  { filename: 'blurry_aadhaar.jpg', documentType: 'AADHAAR', confidenceBp: 6200 },
  { filename: 'holiday_photo.png', documentType: 'UNRECOGNISED', confidenceBp: 0 },
] as const;
