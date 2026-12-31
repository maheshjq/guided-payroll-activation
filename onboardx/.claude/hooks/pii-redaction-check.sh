#!/usr/bin/env bash
# PreToolUse (Write|Edit|MultiEdit): block logger/print calls that carry PII fields
# into backend/src (NFR-03). Single-line check: each logging line is inspected.
source "$(dirname "$0")/_lib.sh"
file="$(json_get .tool_input.file_path)"
case "$file" in */backend/src/*.py|backend/src/*.py) ;; *) exit 0 ;; esac
pii='full_name|email|phone|pan\b|pan_number|aadhaar|income_band|occupation_category|date_of_birth|\bdob\b'
logcall='(logger|logging|log|LOGGER|_log)\.(debug|info|warning|warn|error|exception|critical|log)\(|\bprint\('
hits="$(new_text | grep -nE "$logcall" | grep -iE "$pii")"
if [ -n "$hits" ]; then
  block "PII field in a log or print call in $file (NFR-03). Log case_id and counts only. Offending lines:
$hits"
fi
exit 0
