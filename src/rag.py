import os
from pathlib import Path

import chromadb

from llm import client

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
DB_DIR = BASE_DIR / "chroma_db"

EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
COLLECTION_NAME = "study_notes"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
TOP_K = 3
BATCH_SIZE = 32

#  nomic -embed-text works best when told whether text is a document or a query
DOC_PREFIX = "search_document: "
QUERY_PREFIX= "search_query: "

# -----------1. Load and chunk ----------

def load_documents() -> list[tuple[str, str]]:
    """Read every .txt and .md file in data/ . Returns (filename, text) pairs."""
    docs=[]
    for path in sorted(DATA_DIR.glob("*")):
        if path.suffix.lower() in {".txt" , ".md"}:
            docs.append((path.name, path.read_text(encoding="uth-8")))

    return docs

def chunk_text(text: str, size: int= CHUNK_SIZE, overlap: int = CHUNK_OVERLAP ) -> list[str]:
    """Split text into overlapping fixed-size pieces."""
    text = text.strip()
    step = size - overlap
    chunks = []
    for start in range(0,len(text), step):
        chunk = text[start:start + size].strip()
        if chunk:
            chunks.append(chunk)
    return chunks

# ------------ 2. Embed ----------

def embed(texts: list[str], prefix: str) -> list[list[float]]:
    """Turn a list of texts into a list of vectors. """
    response = client.embeddings.create(
        model= EMBED_MODEL,
        input= [prefix + t for t in texts],
    )
    return [item.embedding for item in response.data]

# ---------- 3. Store and Search ----------

def _db() -> chromadb.ClientAPI:
    return chromadb.PersistentClient(path=str(DB_DIR))

def index_document() -> int:
    """Rebuild the vector database from everything in data/. Returns chunk count."""
    db = _db()
    try:
        db.delete_collection(COLLECTION_NAME) #start fresh so no stable chunks remain





