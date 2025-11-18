import sys
import os
# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from app.agents.coach import get_coach_agent
from app.agents.critic import get_critic_agent
from app.agents.researcher import get_researcher_agent
from app.rag.ingest import ingest_documents
from app.graph import app_graph

def verify_setup():
    print("1. Verifying Agents...")
    try:
        coach = get_coach_agent()
        critic = get_critic_agent()
        researcher = get_researcher_agent()
        print("   ✅ Agents initialized successfully")
    except Exception as e:
        print(f"   ❌ Agent initialization failed: {e}")

    print("\n2. Verifying RAG Setup...")
    if os.path.exists("backend/knowledge_base/guidelines.txt"):
        print("   ✅ Knowledge base content found")
    else:
        print("   ❌ Knowledge base empty")

    print("\n3. Verifying Graph...")
    try:
        # Just check if graph compiles
        if app_graph:
             print("   ✅ Graph compiled successfully")
    except Exception as e:
         print(f"   ❌ Graph compilation failed: {e}")

    print("\nTo fully verify:")
    print("1. Run 'pip install -r backend/requirements.txt'")
    print("2. Set OPENAI_API_KEY in backend/.env")
    print("3. Run 'python backend/app/rag/ingest.py'")
    print("4. Run 'python backend/app/main.py'")

if __name__ == "__main__":
    verify_setup()

