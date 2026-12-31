-- RISK-v1, published by migration (classification_spec.md). Integer points and thresholds only.
INSERT INTO rule_versions (version_id, name, status, low_max, medium_max, points_json, created_at, published_at) VALUES (
    'RISK-v1', 'RISK-v1', 'PUBLISHED', 30, 55,
    '{"age": {"18_25": 15, "26_60": 5, "61_PLUS": 10}, '
    || '"income_band": {"BELOW_3L": 15, "3L_TO_10L": 10, "10L_TO_25L": 5, "ABOVE_25L": 15}, '
    || '"occupation_category": {"SALARIED": 5, "RETIRED": 5, "STUDENT": 10, "SELF_EMPLOYED": 15, "CASH_INTENSIVE_BUSINESS": 30}, '
    || '"geography": {"DOMESTIC_METRO": 5, "DOMESTIC_NON_METRO": 10, "DOMESTIC_HIGH_RISK": 20, "FATF_GREY_LIST": 30, "FATF_BLACK_LIST": 60}}',
    '2026-01-01T00:00:00Z', '2026-01-01T00:00:00Z'
);
