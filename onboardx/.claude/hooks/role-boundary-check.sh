#!/usr/bin/env bash
# PreToolUse (Write|Edit|MultiEdit) on backend/src/onboardx/api/: every route needs a
# require_role(...) or prospect-token dependency (NFR-04). Public routes from
# specs/api_contract.md (health, products, auth/login, POST leads) are allowed, as is
# a route marked with the comment "# public-route".
source "$(dirname "$0")/_lib.sh"
file="$(json_get .tool_input.file_path)"
case "$file" in */backend/src/onboardx/api/*.py|backend/src/onboardx/api/*.py) ;; *) exit 0 ;; esac
result="$(FILE="$file" python3 - <<'PY'
import json, os, re
data = json.loads(os.environ["HOOK_INPUT"])
t = data.get("tool_input", {})
path = os.environ["FILE"]
if "content" in t:
    src = t["content"]
else:
    try:
        src = open(path, encoding="utf-8").read()
    except OSError:
        src = ""
    edits = t.get("edits") or [{"old_string": t.get("old_string", ""), "new_string": t.get("new_string", "")}]
    for e in edits:
        old, new = e.get("old_string", ""), e.get("new_string", "")
        src = src.replace(old, new, 1) if old and old in src else src + "\n" + new
guard = re.compile(r"require_role|prospect_token|require_prospect|get_prospect|prospect_case")
public = re.compile(r"""["'](/api)?/(health|products|auth/login|leads)["']""")
# Router-level dependency covers every route in the file.
if re.search(r"APIRouter\([^)]*dependencies\s*=\s*\[[^\]]*(require_role|prospect)", src, re.S):
    raise SystemExit(0)
route = re.compile(r"@\w+\.(get|post|put|patch|delete)\((.*?)\)\s*\n((?:\s*@.*\n)*)\s*(async\s+)?def\s+(\w+)\s*\((.*?)\)\s*(->[^:]*)?:", re.S)
bad = []
for m in route.finditer(src):
    decorator, sig, name = m.group(2), m.group(6), m.group(5)
    start = src.rfind("\n", 0, m.start())
    prev = src[max(0, start - 200):m.start()]
    if guard.search(decorator) or guard.search(sig) or public.search(decorator) or "# public-route" in prev:
        continue
    bad.append(name)
print(" ".join(bad))
PY
)"
if [ -n "$result" ]; then
  block "Route function(s) without require_role(...) or a prospect-token dependency in $file: $result (NFR-04). Add Depends(require_role(...)) or the prospect dependency, or mark a contract-public route with '# public-route'."
fi
exit 0
