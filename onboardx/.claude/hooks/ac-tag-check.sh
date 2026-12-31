#!/usr/bin/env bash
# PostToolUse (Write|Edit|MultiEdit): warn when a test file under tests/ac/ has no AC-NN
# marker (CLAUDE.md rule 5). PostToolUse cannot undo the write; exit 2 sends the
# warning to Claude so it adds the marker.
source "$(dirname "$0")/_lib.sh"
file="$(json_get .tool_input.file_path)"
case "$file" in */tests/ac/*|tests/ac/*) ;; *) exit 0 ;; esac
case "$(basename "$file")" in test_*.py|*_test.py|*.test.ts|*.test.tsx|*.spec.ts) ;; *) exit 0 ;; esac
if [ -f "$file" ]; then body="$(cat "$file")"; else body="$(new_text)"; fi
if ! printf '%s' "$body" | grep -qE 'AC-[0-9]{2}|test_ac[0-9]{2}'; then
  echo "WARNING from ac-tag-check.sh: $file has no AC-NN marker. Add @pytest.mark.ac(\"AC-NN\") and name tests test_acNN_..." >&2
  exit 2
fi
exit 0
