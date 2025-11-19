# Change: Switch to Legacy Claude Model

## Why
The API key provided is returning `404 Not Found` for all Claude 3 models (`sonnet`, `opus`), likely due to access restrictions or account tier. We will switch to the legacy `claude-2.1` model which has broader availability for older keys.

## What Changes
- Update `MODEL_NAME` default in `backend/app/config.py` to `claude-2.1`.

## Impact
- **Specs**: `backend-api` (Configuration update)
- **Code**: `backend/app/config.py`

