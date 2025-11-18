## Context
Building a scientifically-backed fitness assistant for a hackathon. The goal is to demonstrate a complex multi-agent system with distinct roles and a debate/critique mechanism.

## Goals / Non-Goals
- **Goals**: 
  - Working "Consilium" workflow (Agents debate and agree on a plan).
  - RAG integration with at least 5 scientific PDFs.
  - Functional mobile UI showing the chat and structured plan.
- **Non-Goals**: 
  - Full payment processing.
  - Integration with wearable devices (Apple Health/Fitbit) in MVP.
  - Comprehensive user authentication (simple local auth or mock is fine for demo).

## Decisions
- **Decision**: Use LangGraph for agent orchestration.
  - **Why**: Allows defining cyclic graphs (loops) for the "Critique -> Refine" workflow, which is impossible in linear chains.
- **Decision**: Use FastAPI with WebSockets/SSE.
  - **Why**: Required to stream the "thought process" of multiple agents to the UI in real-time.
- **Decision**: React Native (Expo) for Frontend.
  - **Why**: Cross-platform mobile support and high-quality UI components.

## Risks / Trade-offs
- **Risk**: Latency of multi-agent debate.
  - **Mitigation**: Stream intermediate "thinking" steps to keep user engaged.
- **Risk**: Hallucinations despite RAG.
  - **Mitigation**: "The Critic" agent specifically tasked with safety checks against the context.

## Open Questions
- Which vector database to use for MVP? (ChromaDB local or Pinecone free tier).

