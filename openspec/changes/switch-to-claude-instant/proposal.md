# Change: Switch to Claude Instant

## Why
All major Claude models (`3-sonnet`, `3-opus`, `2.1`, `2.0`) have returned `404 Not Found` for the provided API key. We will try `claude-instant-1.2`, which is the lightest and most widely available model, as a final attempt to get the Anthropic integration working.

## What Changes
- Update `MODEL_NAME` default in `backend/app/config.py` to `claude-instant-1.2`.

## Impact
- **Specs**: `backend-api` (Configuration update)
- **Code**: `backend/app/config.py`

