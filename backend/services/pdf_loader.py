from pathlib import Path

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# ============================================================
# Paths
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]
CHROMA_PATH = BASE_DIR / "chroma_db"

# ============================================================
# Embedding Model
# ============================================================

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# ============================================================
# Load Chroma Database
# ============================================================

vector_db = Chroma(
    persist_directory=str(CHROMA_PATH),
    embedding_function=embeddings,
)