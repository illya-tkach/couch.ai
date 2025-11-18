# Change: Implement Evidenced.AI MVP

## Why
Current fitness solutions lack scientific grounding and personalization. Users struggle with "bro-science" and generic plans that ignore their specific context (stress, injuries, preferences). We need a system that acts as a "medical consilium" rather than a simple chatbot.

## What Changes
- **Architecture**: Introduce a multi-agent system using LangGraph to model specific roles (Doctor, Coach, Nutritionist).
- **Knowledge**: Implement RAG (Retrieval Augmented Generation) to ground advice in scientific literature.
- **Interface**: Create a React Native mobile app for user interaction.
- **Backend**: Deploy a FastAPI service to coordinate agents and stream responses.

## Impact
- **Affected specs**:
  - `agent-orchestration` (New)
  - `knowledge-retrieval` (New)
  - `backend-api` (New)
  - `mobile-client` (New)
- **Affected code**:
  - New Python/LangChain backend service.
  - New React Native codebase.

