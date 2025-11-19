# Change: Fix LangGraph Deprecation

## Why
The backend server fails to start because `ToolExecutor` has been removed from the installed version of `langgraph`.

## What Changes
- Replace `ToolExecutor` with `ToolNode` in `backend/app/graph.py`.
- Update `app_graph` to use the prebuilt `ToolNode`.

## Impact
- **Specs**: `backend-api` (Implementation details updated)
- **Code**: `backend/app/graph.py`

