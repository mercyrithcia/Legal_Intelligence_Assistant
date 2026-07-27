"""
RAG Chain
"""

from langchain.chains import RetrievalQA

from src.llm import load_llm
from src.prompt import LEGAL_PROMPT


def create_rag_chain(retriever):

    llm = load_llm()

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={
            "prompt": LEGAL_PROMPT
        }
    )

    return qa_chain