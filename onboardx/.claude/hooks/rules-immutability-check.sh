#!/usr/bin/env bash
# PreToolUse (Write|Edit|MultiEdit|Bash): protect applied migrations (NFR-05),
# published rule versions (AC-06.5) and append-only tables (NFR-02).
source "$(dirname "$0")/_lib.sh"
tool="$(json_get .tool_name)"

if [ "$tool" = "Bash" ]; then
  cmd="$(json_get .tool_input.command)"
  # Append-only tables (names per specs; extend when the schema adds one).
  tables='documents|document_reviews|screening_results|screenings|decisions|decision_records|overrides|override_audit|band_overrides|risk_band_overrides|notifications|timeline_events|watchlist|watchlist_entries|checklist_versions|schema_migrations'
  if printf '%s' "$cmd" | grep -qiE "\b(update|delete[[:space:]]+from)[[:space:]]+[\"'\`]?($tables)\b"; then
    block "UPDATE or DELETE against an append-only table (NFR-02). Insert a new record instead."
  fi
  if printf '%s' "$cmd" | grep -qiE "\b(update|delete[[:space:]]+from)[[:space:]]+[\"'\`]?rule_versions\b" \
     && printf '%s' "$cmd" | grep -qiE "published|delete[[:space:]]+from"; then
    block "UPDATE or DELETE on a PUBLISHED rule version (AC-06.5, RULE_VERSION_IMMUTABLE). Create and publish a new version."
  fi
  if printf '%s' "$cmd" | grep -qE "backend/migrations/[^ ]*\.sql" \
     && printf '%s' "$cmd" | grep -qE "(sed -i|\brm |\bmv |truncate|git checkout --|>[[:space:]]*[^ ]*backend/migrations/)"; then
    block "Command modifies or removes a migration file (NFR-05). Add a new numbered migration instead."
  fi
  exit 0
fi

file="$(json_get .tool_input.file_path)"
case "$file" in */backend/migrations/*|backend/migrations/*) ;; *) exit 0 ;; esac
dir="$(dirname "$file")"
[ -d "$dir" ] || exit 0
if git -C "$dir" ls-files --error-unmatch "$file" >/dev/null 2>&1; then
  block "$file is a committed migration and is append-only (NFR-05). Create the next numbered migration instead."
fi
exit 0
