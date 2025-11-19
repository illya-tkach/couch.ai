# Change: Fix WebSocket Connection

## Why
The current WebSocket configuration restricts connections from certain origins (like Android emulators or physical devices), preventing the mobile app from communicating with the backend during development.

## What Changes
- Update CORS configuration to allow all origins (`*`) in development mode.
- Improve WebSocket error logging.

## Impact
- **Specs**: `backend-api` (Added connectivity requirements)
- **Code**: `backend/app/config.py`, `backend/app/main.py`

