---
name: pii-log-auditor
description: Find places where OnboardX code or captured logs could emit PII (NFR-03). Use before merge, when the pii-redaction-check hook fires, or when reviewing log output.
---

# PII log auditor

Source: `specs/app_spec.md` NFR-03 and NFR-06.

PII fields: full_name, email, phone, date_of_birth, pan, aadhaar, passport numbers, income_band, occupation_category, and the prospect object as a whole.

## Procedure

1. Code scan: `grep -rnE "(logger|logging|log)\.(debug|info|warning|error|exception|critical)\(|print\(" backend/src` and inspect each hit for PII field names, f-strings or `%s` arguments carrying a prospect, lead or request body, and `repr()` of models.
2. Exception scan: grep `raise .*Error(` for messages that interpolate PII; error responses must not echo PII either.
3. Filter check: confirm the logging filter masks the fields above and is attached to the root logger, and that the JSON formatter includes correlation_id and case_id.
4. Runtime check: run the AC tests with log capture (`python -m pytest tests/ac -q -o log_cli=true --log-cli-level=INFO 2>&1 | tee /tmp/obx-log.txt`) and grep the output for the synthetic names in `specs/screening_spec.md` and the test emails and phones. Any match is a finding.
5. Report file, line, field and fix (log case_id and counts instead).
