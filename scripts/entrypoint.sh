#!/bin/bash

uv run python3 src/train.py
uv run uvicorn src.app:app --host 0.0.0.0 --port 8000