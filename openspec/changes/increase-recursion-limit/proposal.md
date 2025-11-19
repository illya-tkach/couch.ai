# Change: Increase Recursion Limit

## Why
The complex interaction between agents (Researcher, Coach, Nutritionist, Critic) and tools often exceeds the default LangGraph recursion limit of 25 steps, causing the workflow to crash with a `GraphRecursionError`.

## What Changes
- Increase the recursion limit to 100 in `backend/app/main.py`.

## Impact
- **Specs**: `backend-api` (Performance requirement)
- **Code**: `backend/app/main.py`

