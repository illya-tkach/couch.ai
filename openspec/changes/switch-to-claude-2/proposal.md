# Change: Switch to Claude 2.0

## Why
The API key provided is returning `404 Not Found` for `claude-2.1` as well. We will try the base `claude-2.0` model, which is often the fallback for older keys.

## What Changes
- Update `MODEL_NAME` default in `backend/app/config.py` to `claude-2.0`.

## Impact
- **Specs**: `backend-api` (Configuration update)
- **Code**: `backend/app/config.py`

