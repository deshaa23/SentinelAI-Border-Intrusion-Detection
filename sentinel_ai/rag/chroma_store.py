import chromadb
from pathlib import Path

DB_PATH = "sentinel_ai/rag/chroma_db"

client = chromadb.PersistentClient(
    path=DB_PATH
)

collection = client.get_or_create_collection(
    "border_intelligence"
)

def initialize_db():

    docs_path = Path(
        "sentinel_ai/rag/documents"
    )

    docs = list(
        docs_path.glob("*.txt")
    )

    for idx, doc in enumerate(docs):

        text = doc.read_text(
            encoding="utf-8"
        )

        collection.add(
            documents=[text],
            ids=[f"doc_{idx}"]
        )