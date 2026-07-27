# ⚖️ AI-Powered Legal Intelligence Assistant using RAG

An AI-powered Legal Intelligence Assistant that answers legal questions using Retrieval-Augmented Generation (RAG). The system retrieves relevant legal case documents from a vector database and generates accurate, context-aware responses using Large Language Models (LLMs).

---

## 📌 Project Overview

This project combines:

- Retrieval-Augmented Generation (RAG)
- Chroma Vector Database
- HuggingFace Embeddings
- Groq LLM (Llama 3.1)
- Streamlit Web Application

Instead of relying only on an LLM's internal knowledge, the assistant first retrieves relevant legal documents and then generates answers grounded in those documents, reducing hallucinations and improving accuracy.

---

## 🚀 Features

- 📄 Semantic search over legal case documents
- 🤖 AI-generated legal answers using retrieved context
- ⚡ Fast inference using Groq API
- 🧠 HuggingFace sentence embeddings
- 🗂️ ChromaDB vector storage
- 💻 Interactive Streamlit interface
- 🔍 Source-aware legal question answering

---

## 🛠️ Tech Stack

### Programming Language

- Python

### Libraries

- LangChain
- LangChain-Groq
- LangChain-HuggingFace
- ChromaDB
- Sentence Transformers
- Transformers
- Streamlit
- PyTorch
- Pandas
- NumPy

---

## 📂 Project Structure

```
Legal_Intelligence_Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
│
├── src/
│   ├── config.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── prompt.py
│   ├── rag_chain.py
│   └── vector_database.py
│
├── chroma_db/
├── data/
├── notebooks/
├── assets/
└── tests/
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Legal_Intelligence_Assistant.git
```

Move into the project folder

```bash
cd Legal_Intelligence_Assistant
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 💬 Sample Questions

- What is breach of contract?
- What is negligence?
- What is bail?
- What is murder?
- What is property dispute?
- Explain divorce law.

---

## 📊 Workflow

1. Load Legal Documents
2. Split into Chunks
3. Generate Embeddings
4. Store in ChromaDB
5. Retrieve Relevant Documents
6. Send Context to Groq LLM
7. Generate Accurate Legal Response
8. Display Answer in Streamlit

---

## 🎯 Future Improvements

- PDF Upload Support
- Conversation Memory
- Multi-document Search
- Legal Citation Generation
- Case Summarization
- User Authentication
- Chat History

---

## 👩‍💻 Author

**Mercy Rithcia**

GitHub: https://github.com/mercyrithcia

---

## ⭐ If you found this project useful, consider giving it a star!