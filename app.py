import streamlit as st

from src.vector_database import load_vector_database
from src.rag_chain import create_rag_chain

# ---------------------------------------------------
# Page Configuration
# ---------------------------------------------------

st.set_page_config(
    page_title="AI Legal Intelligence Assistant",
    page_icon="⚖️",
    layout="wide"
)

# ---------------------------------------------------
# Sidebar
# ---------------------------------------------------

with st.sidebar:

    st.title("⚖️ AI Legal Assistant")

    st.markdown("---")

    st.markdown("### 📌 Project")

    st.write("""
This application answers legal questions using
Retrieval-Augmented Generation (RAG).

Instead of relying on general knowledge,
it retrieves relevant legal case documents
before generating an answer.
""")

    st.markdown("---")

    st.markdown("### 🤖 AI Models")

    st.write("**LLM:** Llama 3.1 8B (Groq)")
    st.write("**Embeddings:** BAAI/bge-small-en-v1.5")
    st.write("**Vector DB:** ChromaDB")

    st.markdown("---")

    st.markdown("### ⚙️ Technologies")

    st.write("""
- LangChain
- Streamlit
- ChromaDB
- HuggingFace
- Groq API
- Python
""")

    st.markdown("---")

    st.success("Ready to answer legal questions!")

# ---------------------------------------------------
# Title
# ---------------------------------------------------

st.title("⚖️ AI-Powered Legal Intelligence Assistant")

st.caption(
    "Retrieval-Augmented Generation (RAG) using LangChain + ChromaDB + Groq"
)

st.markdown("""
Ask legal questions from the indexed legal case documents using
**Retrieval-Augmented Generation (RAG).**

This assistant retrieves relevant legal case chunks
and generates grounded answers with source citations.
""")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Vector Database", "ChromaDB")

with col2:
    st.metric("LLM", "Llama 3.1")

with col3:
    st.metric("Embedding", "BGE Small")

# ---------------------------------------------------
# Load Models
# ---------------------------------------------------

@st.cache_resource
def initialize():

    retriever = load_vector_database()
    qa_chain = create_rag_chain(retriever)

    return qa_chain

qa_chain = initialize()

# ---------------------------------------------------
# User Input
# ---------------------------------------------------

question = st.text_input(
    "Enter your legal question",
    placeholder="Example: What is breach of contract?"
)

ask_button = st.button(
    "🔍 Get Legal Answer",
    use_container_width=True
)

st.divider()

# ---------------------------------------------------
# Generate Answer
# ---------------------------------------------------

if ask_button:

    if question.strip() == "":

        st.warning("Please enter a legal question.")

    else:

        with st.spinner("Searching legal documents..."):

            try:

                response = qa_chain.invoke(
                    {"query": question}
                )

                answer = response["result"]
                source_docs = response["source_documents"]

                # -----------------------------------------
                # AI Answer
                # -----------------------------------------

                st.subheader("📖 AI Answer")

                with st.container(border=True):
                    st.write(answer)

                st.divider()

                # -----------------------------------------
                # Source Citations
                # -----------------------------------------

                st.subheader("📚 Source Citations")

                if len(source_docs) == 0:

                    st.info("No source documents found.")

                else:

                    for i, doc in enumerate(source_docs, start=1):

                        metadata = doc.metadata

                        case_title = metadata.get("case_title", "N/A")
                        case_id = metadata.get("case_id", "N/A")
                        case_outcome = metadata.get("case_outcome", "N/A")
                        chunk_id = metadata.get("chunk_id", "N/A")

                        with st.container(border=True):

                            st.markdown(f"### 📄 Source {i}")

                            st.write(f"**Case Title:** {case_title}")
                            st.write(f"**Case ID:** {case_id}")
                            st.write(f"**Case Outcome:** {case_outcome}")
                            st.write(f"**Chunk ID:** {chunk_id}")

                        with st.expander(f"📜 View Retrieved Chunk {i}"):

                            st.code(
                                doc.page_content,
                                language="text"
                            )

            except Exception as e:

                st.error(f"Error: {e}")
            st.success("Answer generated successfully!")

# ---------------------------------------------------
# Footer
# ---------------------------------------------------

st.divider()

st.markdown("---")

st.caption(
    "Developed by Mercy Rithcia | AI-Powered Legal Intelligence Assistant | LangChain • ChromaDB • Groq • Streamlit"
)
