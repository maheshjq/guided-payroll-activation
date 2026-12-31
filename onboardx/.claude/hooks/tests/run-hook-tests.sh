#!/usr/bin/env bash
# Runs every OnboardX hook against sample inputs and checks the exit code.
# Usage: .claude/hooks/tests/run-hook-tests.sh   (from onboardx/)
# Builds a throwaway git repo in a temp dir so migration and test-file cases are real.
set -u
H="$(cd "$(dirname "$0")/.." && pwd)"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
git -C "$T" init -q && git -C "$T" config user.email t@example.invalid && git -C "$T" config user.name t
S0="$T/backend/src/onboardx"
mkdir -p "$T/backend/migrations" "$T/backend/tests/ac" "$T/sprint-contracts" "$T/backend/src/onboardx/api"
echo "CREATE TABLE x(id INTEGER);" > "$T/backend/migrations/0001_init.sql"
printf '# Sprint 02 contract\n- Goal: test\n' > "$T/sprint-contracts/sprint-02-substrate.md"
git -C "$T" add -A && git -C "$T" commit -qm init && git -C "$T" checkout -qb sprint/02-substrate
printf 'import pytest\n\n@pytest.mark.ac("AC-06")\ndef test_ac06_1_low():\n    assert True\n' > "$T/backend/tests/ac/test_ac06_tagged.py"
printf 'def test_something():\n    assert True\n' > "$T/backend/tests/ac/test_untagged.py"
mkdir -p "$S0/domain" && git -C "$T" add -A && git -C "$T" commit -qm tests

pass=0; fail=0
run() { # name expected hook json
  local name="$1" want="$2" hook="$3" json="$4" got
  printf '%s' "$json" | CLAUDE_PROJECT_DIR="$T" "$H/$hook" >/dev/null 2>"$T/err"; got=$?
  if [ "$got" = "$want" ]; then pass=$((pass+1)); r=PASS; else fail=$((fail+1)); r=FAIL; fi
  printf '%-4s %-28s %-52s exit=%s (want %s)\n' "$r" "$hook" "$name" "$got" "$want"
}
w() { jq -nc --arg f "$1" --arg c "$2" '{hook_event_name:"PreToolUse",tool_name:"Write",tool_input:{file_path:$f,content:$c}}'; }
e() { jq -nc --arg f "$1" --arg o "$2" --arg n "$3" '{hook_event_name:"PreToolUse",tool_name:"Edit",tool_input:{file_path:$f,old_string:$o,new_string:$n}}'; }
b() { jq -nc --arg c "$1" '{hook_event_name:"PreToolUse",tool_name:"Bash",tool_input:{command:$c}}'; }
S="$T/backend/src/onboardx"

run "logger with case_id only"            0 pii-redaction-check.sh "$(w "$S/services/case.py" 'logger.info("submitted", extra={"case_id": cid, "hits": n})')"
run "logger.info with full_name"          2 pii-redaction-check.sh "$(w "$S/services/case.py" 'logger.info("lead %s", lead.full_name)')"
run "print with email (Edit)"             2 pii-redaction-check.sh "$(e "$S/api/leads.py" 'x' 'print(body.email)')"
run "PII outside backend/src ignored"     0 pii-redaction-check.sh "$(w "$T/docs/x.py" 'print(full_name)')"

run "new migration file"                  0 rules-immutability-check.sh "$(w "$T/backend/migrations/0002_rules.sql" 'INSERT INTO rule_versions ...')"
run "edit committed migration"            2 rules-immutability-check.sh "$(e "$T/backend/migrations/0001_init.sql" 'x' 'y')"
run "Bash SELECT on rule_versions"        0 rules-immutability-check.sh "$(b 'sqlite3 db "SELECT * FROM rule_versions"')"
run "Bash UPDATE published rule"          2 rules-immutability-check.sh "$(b "sqlite3 db \"UPDATE rule_versions SET low_max=40 WHERE status='PUBLISHED'\"")"
run "Bash UPDATE draft rule"              0 rules-immutability-check.sh "$(b "sqlite3 db \"UPDATE rule_versions SET low_max=40 WHERE status='DRAFT'\"")"
# FL-001: tables found in the real schema but missing from the first static list
run "Bash UPDATE risk_classifications"    2 rules-immutability-check.sh "$(b 'sqlite3 db "UPDATE risk_classifications SET band=1"')"
run "Bash DELETE FROM queries"            2 rules-immutability-check.sh "$(b 'sqlite3 db "DELETE FROM queries"')"
run "Bash UPDATE accounts"                2 rules-immutability-check.sh "$(b 'sqlite3 db "UPDATE accounts SET product=1"')"
run "Bash UPDATE checklist_items"         2 rules-immutability-check.sh "$(b 'sqlite3 db "UPDATE checklist_items SET item=1"')"
run "Bash UPDATE cases (guarded by trigger only)" 0 rules-immutability-check.sh "$(b 'sqlite3 db "UPDATE cases SET state=1"')"
run "Bash DELETE FROM decisions"          2 rules-immutability-check.sh "$(b 'sqlite3 db "DELETE FROM decisions WHERE id=1"')"
run "Bash update screening_results"       2 rules-immutability-check.sh "$(b 'sqlite3 db "update screening_results set hits=0"')"
run "Bash sed -i on migration"            2 rules-immutability-check.sh "$(b 'sed -i s/x/y/ backend/migrations/0001_init.sql')"
run "Bash pytest"                         0 rules-immutability-check.sh "$(b 'cd backend && python -m pytest -q')"

GOOD='from fastapi import APIRouter, Depends
router = APIRouter()

@router.get("/api/analyst/cases")
def list_cases(actor=Depends(require_role("KYC_ANALYST"))):
    return []

@router.get("/api/health")
def health():
    return {"status": "ok"}
'
BAD='from fastapi import APIRouter
router = APIRouter()

@router.post("/api/compliance/cases/{case_id}/override")
def override(case_id: str, body: dict):
    return {}
'
run "route with require_role + public"    0 role-boundary-check.sh "$(w "$S/api/analyst.py" "$GOOD")"
run "route without dependency"            2 role-boundary-check.sh "$(w "$S/api/compliance.py" "$BAD")"
run "router-level dependency"             0 role-boundary-check.sh "$(w "$S/api/admin.py" 'router = APIRouter(dependencies=[Depends(require_role("ADMIN"))])
@router.get("/api/admin/users")
def users():
    return []')"
run "non-api file ignored"                0 role-boundary-check.sh "$(w "$S/services/x.py" "$BAD")"

pt() { jq -nc --arg f "$1" '{hook_event_name:"PostToolUse",tool_name:"Write",tool_input:{file_path:$f,content:""}}'; }
run "tagged AC test"                      0 ac-tag-check.sh "$(pt "$T/backend/tests/ac/test_ac06_tagged.py")"
run "untagged AC test (warn)"             2 ac-tag-check.sh "$(pt "$T/backend/tests/ac/test_untagged.py")"
run "unit test outside tests/ac"          0 ac-tag-check.sh "$(pt "$T/backend/tests/unit/test_x.py")"

run "int-only domain code"                0 float-guard.sh "$(w "$S/domain/risk.py" 'def band(score: int, low_max: int) -> str:  # never float here
    return "LOW" if score <= low_max else "MEDIUM"')"
run "float annotation in domain"          2 float-guard.sh "$(w "$S/domain/risk.py" 'def band(score: float) -> str: ...')"
run "decimal literal in domain (Edit)"    2 float-guard.sh "$(e "$S/domain/risk.py" 'x' 'THRESHOLD = 0.8')"
run "float outside domain ignored"        0 float-guard.sh "$(w "$S/services/x.py" 'x: float = 1.0')"

run "session start prints contract"       0 session-start-context.sh '{"hook_event_name":"SessionStart","source":"startup"}'
grep -q "Sprint 02 contract" <(printf '{}' | CLAUDE_PROJECT_DIR="$T" "$H/session-start-context.sh") && echo "PASS session-start-context.sh output contains the sprint-02 contract" || { echo "FAIL session-start output"; fail=$((fail+1)); }

run "stop, clean tree"                    0 stop-test-gate.sh '{"hook_event_name":"Stop","stop_hook_active":false}'
echo "x = 1" > "$S/domain/new.py"
run "stop, source changed"                2 stop-test-gate.sh '{"hook_event_name":"Stop","stop_hook_active":false}'
run "stop, already reminded"              0 stop-test-gate.sh '{"hook_event_name":"Stop","stop_hook_active":true}'

echo "TOTAL pass=$pass fail=$fail"
[ "$fail" = 0 ]
