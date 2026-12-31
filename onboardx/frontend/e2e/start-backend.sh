#!/usr/bin/env bash
# Playwright webServer: build the UI, then run the real backend on a fresh SQLite file.
set -euo pipefail
FRONTEND="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
BACKEND="$FRONTEND/../backend"
: "${ONBOARDX_DB:?ONBOARDX_DB must point to a temp database file}"
PORT="${E2E_PORT:-8000}"

if [ ! -x "$BACKEND/.venv/bin/python" ]; then
  python3 -m venv "$BACKEND/.venv"
  "$BACKEND/.venv/bin/pip" install --quiet -r "$BACKEND/requirements-dev.txt"
fi

(cd "$FRONTEND" && npm run build >/dev/null)
rm -f "$ONBOARDX_DB" "$ONBOARDX_DB-wal" "$ONBOARDX_DB-shm"

cd "$BACKEND"
exec "$BACKEND/.venv/bin/python" -m uvicorn onboardx.main:app --app-dir "$BACKEND/src" --host 127.0.0.1 --port "$PORT"
