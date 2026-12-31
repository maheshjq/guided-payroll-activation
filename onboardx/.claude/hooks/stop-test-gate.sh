#!/usr/bin/env bash
# Stop (harness base hook, local stand-in): if source, tests or migrations changed and
# Claude has not been reminded yet this turn, ask it to run the tests before stopping.
source "$(dirname "$0")/_lib.sh"
[ "$(json_get .stop_hook_active)" = "true" ] && exit 0
root="${CLAUDE_PROJECT_DIR:-$(json_get .cwd)}"
root="${root:-.}"
changed="$(git -C "$root" status --porcelain 2>/dev/null | grep -E '(backend/(src|tests|migrations)|frontend/(src|e2e))/' | head -n 10)"
if [ -n "$changed" ]; then
  echo "Source changed but the turn is ending. Run the gates before stopping: cd backend && lint-imports && python -m pytest -q; cd frontend && npm test. Changed files:
$changed" >&2
  exit 2
fi
exit 0
