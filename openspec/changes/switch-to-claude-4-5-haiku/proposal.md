# Change: Switch to Claude 4.5 Haiku

## Why
The user explicitly requested "haiku 4.5" after previous models failed. Given the current date is November 2025, Claude 4.5 Haiku (released Oct 2025) is the latest efficient model.

## What Changes
- Update `MODEL_NAME` default in `backend/app/config.py` to `claude-4-5-haiku-20251015`.

## Impact
- **Specs**: `backend-api` (Configuration update)
- **Code**: `backend/app/config.py`

