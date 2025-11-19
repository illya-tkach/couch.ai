try:
    from langchain_community.vectorstores import Chroma
    CHROMA_AVAILABLE = True
except ImportError:
    CHROMA_AVAILABLE = False

from langchain_openai import OpenAIEmbeddings
try:
    from langchain_community.embeddings import SentenceTransformerEmbeddings
except ImportError:
    SentenceTransformerEmbeddings = None

from app.config import settings
import logging
import os

logger = logging.getLogger(__name__)

def get_retriever(k: int = 3):
    """
    Get the retriever from the vector store.
    """
    if not CHROMA_AVAILABLE:
        logger.warning("ChromaDB not available. RAG disabled.")
        return None

    if settings.OPENAI_API_KEY:
        embeddings = OpenAIEmbeddings()
    elif SentenceTransformerEmbeddings:
        embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    else:
        logger.error("No embedding model available.")
        return None
        
    if not os.path.exists(settings.CHROMA_PERSIST_DIRECTORY):
        logger.error("Vector store not found. Run ingest.py first.")
        return None

    vectorstore = Chroma(
        persist_directory=settings.CHROMA_PERSIST_DIRECTORY,
        embedding_function=embeddings
    )
    
    return vectorstore.as_retriever(search_kwargs={"k": k})
