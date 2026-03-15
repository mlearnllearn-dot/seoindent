#!/usr/bin/env bash
set -e

# Default port for Heroku/Cloud platforms
PORT=${PORT:-8000}

exec uvicorn main:app --host 0.0.0.0 --port "$PORT"
