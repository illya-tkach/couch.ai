# Evidenced.AI Backend

Multi-agent fitness coaching system powered by LangGraph and FastAPI.

## Setup

1. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp env.example .env
# Edit .env with your API keys
```

4. Run the server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Architecture

- **app/main.py** - FastAPI application entry point
- **app/agents/** - Individual agent implementations
- **app/graph.py** - LangGraph orchestration
- **app/rag/** - RAG implementation and vector store
- **knowledge_base/** - Scientific PDFs for RAG

## Agents

1. **Chief of Staff** - Orchestrates the workflow
2. **Dr. Science** - RAG-based scientific research
3. **Coach Carter** - Workout planning
4. **Nutritionist** - Diet planning
5. **The Critic** - Safety and quality validation
