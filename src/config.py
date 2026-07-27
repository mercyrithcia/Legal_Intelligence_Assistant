"""
Project Configuration File
AI-Powered Legal Intelligence Assistant
"""

from pathlib import Path

# ==========================================
# Project Paths
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"

CHROMA_DB_DIR = PROJECT_ROOT / "chroma_db"

MODEL_DIR = PROJECT_ROOT / "models"

# ==========================================
# Data Files
# ==========================================

RAW_DATA = DATA_DIR / "legal_text_classification.csv"

CLEAN_DATA = DATA_DIR / "legal_text_cleaned.csv"

CHUNK_DATA = DATA_DIR / "legal_chunks.csv"

# ==========================================
# Embedding Model
# ==========================================

EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

# ==========================================
# Chunk Parameters
# ==========================================

CHUNK_SIZE = 500

CHUNK_OVERLAP = 100

TOP_K = 5