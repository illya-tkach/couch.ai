# Change: Revert Recursion Limit Increase

## Why
The user explicitly requested not to increase the recursion limit. We will revert the change and instead rely on the default limit (25). If the workflow hits this limit, it indicates a need for optimization or a simpler workflow, rather than just allowing more steps.

## What Changes
- Remove `recursion_limit=100` from `backend/app/main.py`.

## Impact
- **Specs**: `backend-api` (Revert performance requirement)
- **Code**: `backend/app/main.py`

