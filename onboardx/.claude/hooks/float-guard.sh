#!/usr/bin/env bash
# PreToolUse (Write|Edit|MultiEdit): block the float type in backend/src/onboardx/domain/ (NFR-01).
source "$(dirname "$0")/_lib.sh"
file="$(json_get .tool_input.file_path)"
case "$file" in */backend/src/onboardx/domain/*.py|backend/src/onboardx/domain/*.py) ;; *) exit 0 ;; esac
# Ignore comments; flag the float type, float() calls and decimal float literals.
hits="$(new_text | sed 's/#.*$//' | grep -nE '\bfloat\b|(^|[^0-9A-Za-z_."])[0-9]+\.[0-9]+([^0-9A-Za-z_.]|$)')"
if [ -n "$hits" ]; then
  block "float or decimal literal in the domain layer ($file). Use integers: points, thresholds, scores and basis points (NFR-01). Lines:
$hits"
fi
exit 0
