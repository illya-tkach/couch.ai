import os
from typing import List
from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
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

logger = logging.getLogger(__name__)

def ingest_documents():
    """
    Ingest PDFs from the knowledge base directory into ChromaDB.
    """
    if not CHROMA_AVAILABLE:
        logger.error("ChromaDB not available. Skipping ingestion.")
        return

    if not os.path.exists(settings.KNOWLEDGE_BASE_PATH):
        os.makedirs(settings.KNOWLEDGE_BASE_PATH)
        logger.warning(f"Created empty knowledge base at {settings.KNOWLEDGE_BASE_PATH}")
        return

    # Load Documents
    logger.info(f"Loading documents from {settings.KNOWLEDGE_BASE_PATH}...")
    
    loaders = [
        DirectoryLoader(settings.KNOWLEDGE_BASE_PATH, glob="**/*.pdf", loader_cls=PyPDFLoader),
        DirectoryLoader(settings.KNOWLEDGE_BASE_PATH, glob="**/*.txt", loader_cls=TextLoader),
    ]
    
    documents = []
    for loader in loaders:
        try:
            documents.extend(loader.load())
        except Exception as e:
            logger.warning(f"Error loading docs: {e}")
    
    if not documents:
        logger.warning("No PDF documents found in knowledge base.")
        return

    # Split Documents
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = text_splitter.split_documents(documents)
    logger.info(f"Split into {len(chunks)} chunks.")

    # Create Embeddings
    # Using OpenAI for quality, can switch to SentenceTransformer for local
    if settings.OPENAI_API_KEY:
        embeddings = OpenAIEmbeddings()
    elif SentenceTransformerEmbeddings:
        logger.info("Using local embeddings (SentenceTransformer)")
        embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
    else:
        logger.error("No embedding model available.")
        return

    # Store in Chroma
    logger.info("Creating vector store...")
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=settings.CHROMA_PERSIST_DIRECTORY
    )
    vectorstore.persist()
    logger.info(f"Vector store created at {settings.CHROMA_PERSIST_DIRECTORY}")

if __name__ == "__main__":
    ingest_documents()
