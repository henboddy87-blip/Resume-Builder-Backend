#!/usr/bin/env bash
# Run from the backend/ directory
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
