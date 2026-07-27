"""
Vector Database Loader
"""

from langchain_chroma import Chroma

from src.embeddings import load_embedding_model
from src.config import CHROMA_DB_DIR


def load_vector_database():

    embedding_model = load_embedding_model()

    vector_db = Chroma(
        persist_directory=str(CHROMA_DB_DIR),
        embedding_function=embedding_model
    )

    retriever = vector_db.as_retriever(
        search_kwargs={"k": 5}
    )

    return retriever