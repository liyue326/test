#!/usr/bin/env bash
# 本地启动 FastAPI（默认 SQLite，无需 Docker）
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/backend"

if [ ! -d .venv ]; then
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
exec python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
