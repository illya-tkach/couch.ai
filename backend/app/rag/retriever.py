from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_community.embeddings import SentenceTransformerEmbeddings
from app.config import settings
import logging

logger = logging.getLogger(__name__)

def get_retriever(k: int = 3):
    """
    Get the retriever from the vector store.
    """
    if settings.OPENAI_API_KEY:
        embeddings = OpenAIEmbeddings()
    else:
        embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
        
    if not os.path.exists(settings.CHROMA_PERSIST_DIRECTORY):
        logger.error("Vector store not found. Run ingest.py first.")
        return None

    vectorstore = Chroma(
        persist_directory=settings.CHROMA_PERSIST_DIRECTORY,
        embedding_function=embeddings
    )
    
    return vectorstore.as_retriever(search_kwargs={"k": k})

import os

