from langchain.tools import tool
from app.rag.retriever import get_retriever
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from app.config import settings

@tool
def consult_guidelines(query: str) -> str:
    """
    Search scientific guidelines and recovery protocols.
    Use this to find safety information, contraindications, and evidence-based practices.
    """
    retriever = get_retriever(k=3)
    if not retriever:
        return "Knowledge base is not available (RAG disabled due to missing vector store)."
        
    docs = retriever.get_relevant_documents(query)
    if not docs:
        return "No specific guidelines found in the knowledge base."
        
    return "\n\n".join([f"Source: {d.metadata.get('source', 'Unknown')}\nContent: {d.page_content}" for d in docs])

def get_researcher_agent():
    if settings.ANTHROPIC_API_KEY:
        llm = ChatAnthropic(
            model=settings.MODEL_NAME,
            temperature=0.2,
            api_key=settings.ANTHROPIC_API_KEY
        )
    else:
        from langchain_openai import ChatOpenAI
        llm = ChatOpenAI(
            model="gpt-4-turbo-preview", 
            temperature=0.2, 
            api_key=settings.OPENAI_API_KEY
        )
    
    tools = [consult_guidelines]
    llm_with_tools = llm.bind_tools(tools)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are Dr. Science, a research specialist.
        Your role is to ground all advice in scientific literature.
        You DO NOT create workout plans yourself. You provide the constraints and evidence.
        ALWAYS cite your sources from the tools.
        If the Coach proposes something unsafe, you must flag it citing the specific guideline.
        """),
        MessagesPlaceholder(variable_name="messages"),
    ])
    
    return prompt | llm_with_tools
