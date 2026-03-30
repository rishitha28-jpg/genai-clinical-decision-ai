import os
from typing import List
from langchain_community.document_loaders import PyPDFLoader
from backend.utils.logger import logger


def load_pdfs(folder_path: str) -> List:
    """
    Load all PDF documents from a folder.

    Args:
        folder_path (str): Path to folder containing PDFs

    Returns:
        List: Loaded documents
    """

    documents = []

    try:
        if not os.path.exists(folder_path):
            logger.warning(f"Folder not found: {folder_path}")
            return documents

        files = os.listdir(folder_path)

        if not files:
            logger.warning("No files found in folder")
            return documents

        for file in files:
            if file.endswith(".pdf"):
                file_path = os.path.join(folder_path, file)

                try:
                    loader = PyPDFLoader(file_path)
                    docs = loader.load()

                    # ✅ Add metadata
                    for doc in docs:
                        doc.metadata["source"] = file

                    documents.extend(docs)

                    logger.info(f"Loaded PDF: {file}")

                except Exception as e:
                    logger.error(f"Error loading {file}: {str(e)}")

        logger.info(f"Total documents loaded: {len(documents)}")

        return documents

    except Exception as e:
        logger.error(f"PDF Loader Error: {str(e)}")
        return []