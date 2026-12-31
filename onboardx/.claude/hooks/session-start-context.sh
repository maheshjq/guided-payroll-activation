#!/usr/bin/env bash
# SessionStart (harness base hook, local stand-in): print the active sprint contract.
# stdout from a SessionStart hook is added to Claude's context.
source "$(dirname "$0")/_lib.sh"
root="${CLAUDE_PROJECT_DIR:-$(json_get .cwd)}"
root="${root:-.}"
dir="$root/sprint-contracts"
[ -d "$dir" ] || dir="$root/onboardx/sprint-contracts"
[ -d "$dir" ] || { echo "OnboardX: no sprint-contracts folder found."; exit 0; }
branch="$(git -C "$root" rev-parse --abbrev-ref HEAD 2>/dev/null)"
contract=""
case "$branch" in sprint/*) contract="$(ls "$dir"/sprint-"${branch#sprint/}"*.md 2>/dev/null | head -n1)";; esac
[ -n "$contract" ] || contract="$(ls -t "$dir"/sprint-*.md 2>/dev/null | head -n1)"
[ -n "$contract" ] || { echo "OnboardX: no sprint contract found in $dir."; exit 0; }
echo "OnboardX active sprint contract (branch ${branch:-unknown}): ${contract#$root/}"
echo "-----"
cat "$contract"
exit 0
