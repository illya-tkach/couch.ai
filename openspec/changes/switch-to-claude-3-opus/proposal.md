# Change: Switch to Claude 3 Opus

## Why
The model `claude-3-sonnet-20240229` is also returning `404 Not Found`, suggesting the API key may only have access to specific models or that model ID is incorrect for this account tier. We will try `claude-3-opus-20240229` as a fallback.

## What Changes
- Update `MODEL_NAME` default in `backend/app/config.py` to `claude-3-opus-20240229`.

## Impact
- **Specs**: `backend-api` (Configuration update)
- **Code**: `backend/app/config.py`

