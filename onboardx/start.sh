#!/usr/bin/env bash
# Start OnboardX: API and (if built) UI on http://localhost:8000.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BACKEND="$ROOT/backend"
FRONTEND="$ROOT/frontend"
PYTHON="${PYTHON:-python3.13}"
command -v "$PYTHON" >/dev/null 2>&1 || PYTHON=python3

if [ ! -x "$BACKEND/.venv/bin/python" ]; then
  echo "Creating virtualenv in backend/.venv"
  "$PYTHON" -m venv "$BACKEND/.venv"
fi
"$BACKEND/.venv/bin/python" -m pip install --quiet --disable-pip-version-check -r "$BACKEND/requirements.txt"

if [ -f "$FRONTEND/package.json" ] && [ ! -d "$FRONTEND/dist" ]; then
  echo "Building the frontend"
  (cd "$FRONTEND" && npm ci && npm run build)
fi

cd "$BACKEND"
exec "$BACKEND/.venv/bin/python" -m uvicorn onboardx.main:app --app-dir "$BACKEND/src" \
  --host "${HOST:-0.0.0.0}" --port "${PORT:-8000}"
