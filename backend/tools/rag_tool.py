import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from backend.core.config import settings
from backend.utils.logger import logger


class RAGService:
    """
    Retrieval-Augmented Generation (RAG) Service
    Handles vector DB loading and retrieval
    """

    def __init__(self):
        self.db_path = settings.VECTOR_DB_PATH
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.db = self._load_db()

    def _load_db(self):
        """
        Load FAISS vector database safely
        """
        try:
            if not os.path.exists(self.db_path):
                logger.warning(f"Vector DB not found at: {self.db_path}")
                return None

            db = FAISS.load_local(
                self.db_path,
                self.embeddings
            )

            logger.info("Vector DB loaded successfully")
            return db

        except Exception as e:
            logger.error(f"RAG load error: {str(e)}")
            return None

    def get_retriever(self, k: int = 3):
        """
        Get retriever instance
        """
        if not self.db:
            logger.warning("Retriever requested but DB not loaded")
            return None

        return self.db.as_retriever(search_kwargs={"k": k})

    def retrieve(self, query: str, k: int = 3):
        """
        Retrieve relevant documents
        """
        retriever = self.get_retriever(k)

        if not retriever:
            return []

        try:
            docs = retriever.get_relevant_documents(query)
            return docs

        except Exception as e:
            logger.error(f"Retrieval error: {str(e)}")
            return []


# ✅ Singleton instance
rag_service = RAGService()