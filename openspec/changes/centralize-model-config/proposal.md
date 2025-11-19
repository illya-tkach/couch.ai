# Change: Centralize Model Configuration

## Why
The users are experiencing `404 not_found_error` with the hardcoded model `claude-3-5-sonnet-20240620`. Centralizing the model name in the configuration allows for easy switching to available models (like `claude-3-sonnet-20240229` or `claude-3-opus-20240229`) without editing multiple files.

## What Changes
- Add `MODEL_NAME` to `backend/app/config.py` with a default of `claude-3-sonnet-20240229` (widely available).
- Update all agents (`coach.py`, `critic.py`, `nutritionist.py`, `researcher.py`) to use `settings.MODEL_NAME`.

## Impact
- **Specs**: `backend-api` (Configuration requirement)
- **Code**: `backend/app/config.py`, `backend/app/agents/*.py`

