# OnboardX hooks

Bash hooks wired in `../settings.json` (project use) and `hooks.json` (plugin use). Each reads the hook JSON from stdin with `jq`, or `python3` when `jq` is absent (force the fallback with `OBX_HOOKS_NO_JQ=1`). A blocking hook exits 2 with a message on stderr. Shared parsing lives in `_lib.sh`.

| Hook | Event and matcher | Blocks or warns on |
| :-- | :-- | :-- |
| `pii-redaction-check.sh` | PreToolUse, Write, Edit, MultiEdit | logger or print lines in `backend/src` naming full_name, email, phone, pan, aadhaar, income_band, occupation_category, date_of_birth (NFR-03) |
| `rules-immutability-check.sh` | PreToolUse, Write, Edit, MultiEdit and Bash | edits to committed files in `backend/migrations/`; Bash UPDATE or DELETE on append-only tables or PUBLISHED rule versions; `sed -i`, `rm`, `mv` on migrations (NFR-02, NFR-05, AC-06.5) |
| `role-boundary-check.sh` | PreToolUse, Write, Edit, MultiEdit | route functions in `backend/src/onboardx/api/` without `require_role(...)` or a prospect-token dependency; contract-public routes and `# public-route` are allowed (NFR-04) |
| `float-guard.sh` | PreToolUse, Write, Edit, MultiEdit | `float` or decimal literals in `backend/src/onboardx/domain/` (NFR-01) |
| `ac-tag-check.sh` | PostToolUse, Write, Edit, MultiEdit | warns (exit 2 feeds back to Claude; the write already happened) when a test file in `tests/ac/` has no AC-NN marker |
| `session-start-context.sh` | SessionStart | prints the sprint contract matching the `sprint/*` branch, else the newest contract (harness base hook) |
| `stop-test-gate.sh` | Stop | asks Claude once to run the test gates when backend or frontend source changed; skipped when `stop_hook_active` is true (harness base hook) |

Known limits: the PII and float checks inspect line by line, so a log call split across lines is checked only on lines that contain both the call and the field. Table names in the immutability check follow the specs and must be extended if the schema adds an append-only table.

## How to test

From `onboardx/`:

```bash
.claude/hooks/tests/run-hook-tests.sh                    # jq path
OBX_HOOKS_NO_JQ=1 .claude/hooks/tests/run-hook-tests.sh  # python3 fallback path
```

The script builds a throwaway git repository in a temp directory (with a committed migration and sample AC tests), feeds each hook a sample JSON input and checks the exit code. A single case can be run by hand, for example:

```bash
echo '{"tool_name":"Write","tool_input":{"file_path":"/x/backend/src/onboardx/domain/risk.py","content":"score: float = 0"}}' \
  | .claude/hooks/float-guard.sh; echo "exit=$?"
```

## Observed results (2026-12-31)

Both runs (jq and python3 fallback) reported `TOTAL pass=28 fail=0`:

```
PASS pii-redaction-check.sh       logger with case_id only                             exit=0 (want 0)
PASS pii-redaction-check.sh       logger.info with full_name                           exit=2 (want 2)
PASS pii-redaction-check.sh       print with email (Edit)                              exit=2 (want 2)
PASS pii-redaction-check.sh       PII outside backend/src ignored                      exit=0 (want 0)
PASS rules-immutability-check.sh  new migration file                                   exit=0 (want 0)
PASS rules-immutability-check.sh  edit committed migration                             exit=2 (want 2)
PASS rules-immutability-check.sh  Bash SELECT on rule_versions                         exit=0 (want 0)
PASS rules-immutability-check.sh  Bash UPDATE published rule                           exit=2 (want 2)
PASS rules-immutability-check.sh  Bash UPDATE draft rule                               exit=0 (want 0)
PASS rules-immutability-check.sh  Bash DELETE FROM decisions                           exit=2 (want 2)
PASS rules-immutability-check.sh  Bash update screening_results                        exit=2 (want 2)
PASS rules-immutability-check.sh  Bash sed -i on migration                             exit=2 (want 2)
PASS rules-immutability-check.sh  Bash pytest                                          exit=0 (want 0)
PASS role-boundary-check.sh       route with require_role + public                     exit=0 (want 0)
PASS role-boundary-check.sh       route without dependency                             exit=2 (want 2)
PASS role-boundary-check.sh       router-level dependency                              exit=0 (want 0)
PASS role-boundary-check.sh       non-api file ignored                                 exit=0 (want 0)
PASS ac-tag-check.sh              tagged AC test                                       exit=0 (want 0)
PASS ac-tag-check.sh              untagged AC test (warn)                              exit=2 (want 2)
PASS ac-tag-check.sh              unit test outside tests/ac                           exit=0 (want 0)
PASS float-guard.sh               int-only domain code                                 exit=0 (want 0)
PASS float-guard.sh               float annotation in domain                           exit=2 (want 2)
PASS float-guard.sh               decimal literal in domain (Edit)                     exit=2 (want 2)
PASS float-guard.sh               float outside domain ignored                         exit=0 (want 0)
PASS session-start-context.sh     session start prints contract                        exit=0 (want 0)
PASS session-start-context.sh output contains the sprint-02 contract
PASS stop-test-gate.sh            stop, clean tree                                     exit=0 (want 0)
PASS stop-test-gate.sh            stop, source changed                                 exit=2 (want 2)
PASS stop-test-gate.sh            stop, already reminded                               exit=0 (want 0)
TOTAL pass=28 fail=0
```
