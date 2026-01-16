import chromadb
from chromadb.config import Settings

# 🧠 Persistent Vector DB Client
client = chromadb.PersistentClient(
    path="vectorstore/chroma",
    settings=Settings(allow_reset=True)  # Optional, useful in dev phase
)

# 📚 Create or get collection
collection = client.get_or_create_collection(name="chapter_versions")


def save_version(chapter_number: int, version_type: str, content: str):
    """
    Save a version (original or rewritten) of a chapter to Chroma DB.
    """
    doc_id = f"chapter_{chapter_number}_{version_type}"

    # Remove if already exists (avoid duplicates)
    try:
        collection.delete(ids=[doc_id])
    except Exception:
        pass  # No existing doc — safe to ignore

    # Add new document
    collection.add(
        documents=[content],
        ids=[doc_id],
        metadatas=[{
            "chapter": chapter_number,
            "type": version_type
        }]
    )

    print(f"✅ Saved {version_type} version for Chapter {chapter_number}")


def search_versions(query: str, top_k: int = 3):
    """
    Search previous chapter versions based on query.
    Returns top_k most relevant results.
    """
    try:
        results = collection.query(
            query_texts=[query],
            n_results=top_k
        )
        return results
    except Exception as e:
        print(f"❌ Search Error: {e}")
        return {"error": str(e), "results": []}
