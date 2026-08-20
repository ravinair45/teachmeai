from pathlib import Path
import shutil

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyMuPDFLoader

# ============================================================
# Configuration
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]

BOOKS_PATH = BASE_DIR / "books"
CHROMA_PATH = BASE_DIR / "chroma_db"

print("=" * 60)
print("TeachMe AI Tutor - Building Vector Database")
print("=" * 60)

# ============================================================
# Delete existing database
# ============================================================

if CHROMA_PATH.exists():
    shutil.rmtree(CHROMA_PATH)

# ============================================================
# Embedding Model
# ============================================================

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

# ============================================================
# Load PDFs
# ============================================================

documents = []

pdf_files = list(BOOKS_PATH.rglob("*.pdf"))

print(f"\nFound {len(pdf_files)} PDF(s)\n")

for pdf in pdf_files:

    relative_path = pdf.relative_to(BOOKS_PATH)

    print(f"Loading: {relative_path}")

    try:
        loader = PyMuPDFLoader(str(pdf))
        pages = loader.load()

        class_name = relative_path.parts[0]
        subject = relative_path.parts[1]
        book_name = pdf.name

        for page in pages:
            page.metadata["class"] = class_name
            page.metadata["subject"] = subject
            page.metadata["book"] = book_name

        documents.extend(pages)

    except Exception as e:
        print(f"Skipped {pdf.name}")
        print(e)

print(f"\nLoaded {len(documents)} pages.")

# ============================================================
# Split into chunks
# ============================================================

splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150,
)

chunks = splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks.")

# ============================================================
# Create Chroma DB
# ============================================================

vector_db = Chroma(
    persist_directory=str(CHROMA_PATH),
    embedding_function=embeddings,
)

# ============================================================
# Insert in batches
# ============================================================

BATCH_SIZE = 50

for i in range(0, len(chunks), BATCH_SIZE):

    batch = chunks[i:i + BATCH_SIZE]

    print(f"Embedding batch {(i // BATCH_SIZE) + 1} / {(len(chunks) + BATCH_SIZE - 1) // BATCH_SIZE}")

    vector_db.add_documents(batch)

print("\nDatabase created successfully!")
print(f"Location : {CHROMA_PATH}")
print(f"Chunks   : {len(chunks)}")