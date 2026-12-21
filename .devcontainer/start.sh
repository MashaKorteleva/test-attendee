#!/usr/bin/env bash
# Starts the app in the background, detached from this shell so it keeps running.
# Safe to run more than once: does nothing if the app already answers.
cd "$(dirname "$0")/.."
if curl -s -o /dev/null http://localhost:8000/; then
  exit 0
fi
setsid nohup python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000 \
  >> "$HOME/uvicorn.log" 2>&1 < /dev/null &
