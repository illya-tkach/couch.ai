# Change: Fix Haiku Model Alias

## Why
The model ID `claude-4-5-haiku-20251015` was incorrect and returned a 404 error. The correct alias for the latest Haiku model is `claude-haiku-4-5`.

## What Changes
- Update `MODEL_NAME` default in `backend/app/config.py` to `claude-haiku-4-5`.

## Impact
- **Specs**: `backend-api` (Configuration update)
- **Code**: `backend/app/config.py`

