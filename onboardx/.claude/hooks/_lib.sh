#!/usr/bin/env bash
# Shared helpers for OnboardX hooks. Source this file; do not run it.
# Reads the hook JSON once from stdin into HOOK_INPUT and exposes json_get.

HOOK_INPUT="$(cat)"
export HOOK_INPUT

# json_get <jq-path>  e.g. json_get .tool_input.file_path
# Uses jq when present, else python3. Prints an empty string when absent.
json_get() {
  local path="$1"
  if [ -z "${OBX_HOOKS_NO_JQ:-}" ] && command -v jq >/dev/null 2>&1; then
    printf '%s' "$HOOK_INPUT" | jq -r "($path) // empty" 2>/dev/null
  else
    HOOK_PATH="$path" python3 - <<'PY'
import json, os
data = json.loads(os.environ.get("HOOK_INPUT") or "{}")
cur = data
for part in [p for p in os.environ["HOOK_PATH"].split(".") if p]:
    cur = cur.get(part) if isinstance(cur, dict) else None
    if cur is None:
        break
if cur is not None:
    print(cur if isinstance(cur, str) else json.dumps(cur), end="")
PY
  fi
}

# new_text: the text a Write or Edit introduces (content, new_string, or MultiEdit edits).
new_text() {
  if [ -z "${OBX_HOOKS_NO_JQ:-}" ] && command -v jq >/dev/null 2>&1; then
    printf '%s' "$HOOK_INPUT" | jq -r '[.tool_input.content, .tool_input.new_string, (.tool_input.edits // [] | .[].new_string)] | map(select(. != null)) | join("\n")' 2>/dev/null
  else
    python3 - <<'PY'
import json, os
t = json.loads(os.environ.get("HOOK_INPUT") or "{}").get("tool_input", {})
parts = [t.get("content"), t.get("new_string")] + [e.get("new_string") for e in t.get("edits", [])]
print("\n".join(p for p in parts if p), end="")
PY
  fi
}

block() { echo "BLOCKED by $(basename "$0"): $*" >&2; exit 2; }
