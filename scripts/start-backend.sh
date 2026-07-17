#!/usr/bin/env bash
set -e

ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"

echo "Starting Facility AI Backend on :8000..."
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
