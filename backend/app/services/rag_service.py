"""Optional RAG layer for grounding suggestions in a small knowledge base.

This is intentionally lightweight for the prototype. The vector store is built
in-memory from the text files in ``backend/knowledge_base`` and queried with the
job description. If embeddings cannot be created (e.g. no API key), retrieval is
skipped gracefully and an empty string is returned.
"""

from functools import lru_cache
from pathlib import Path
from typing import Optional

from app.config import settings

KNOWLEDGE_BASE_DIR = Path(__file__).resolve().parents[2] / "knowledge_base"

_vector_store = None
_build_attempted = False


def _load_documents() -> list:
    from langchain_core.documents import Document

    docs: list[Document] = []
    if not KNOWLEDGE_BASE_DIR.exists():
        return docs
    for path in sorted(KNOWLEDGE_BASE_DIR.glob("*.txt")):
        try:
            content = path.read_text(encoding="utf-8")
        except OSError:
            continue
        if content.strip():
            docs.append(Document(page_content=content, metadata={"source": path.name}))
    return docs


def build_vector_store():
    """Build (and cache) the vector store from the knowledge base.

    Returns the store instance, or ``None`` if it cannot be built.
    """
    global _vector_store, _build_attempted
    if _vector_store is not None or _build_attempted:
        return _vector_store

    _build_attempted = True

    if not settings.openai_api_key:
        return None

    documents = _load_documents()
    if not documents:
        return None

    try:
        from langchain.text_splitter import RecursiveCharacterTextSplitter
        from langchain_openai import OpenAIEmbeddings

        splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
        chunks = splitter.split_documents(documents)
        embeddings = OpenAIEmbeddings(api_key=settings.openai_api_key)

        if settings.vector_db_type.lower() == "faiss":
            from langchain_community.vectorstores import FAISS

            _vector_store = FAISS.from_documents(chunks, embeddings)
        else:
            from langchain_community.vectorstores import Chroma

            _vector_store = Chroma.from_documents(chunks, embeddings)
    except Exception:  # noqa: BLE001 - RAG is optional, never break the flow.
        _vector_store = None

    return _vector_store


def retrieve_context(query: str, k: int = 3) -> str:
    """Return concatenated relevant chunks for the query, or empty string."""
    store = build_vector_store()
    if store is None:
        return ""
    try:
        results = store.similarity_search(query, k=k)
    except Exception:  # noqa: BLE001
        return ""
    return "\n\n".join(doc.page_content for doc in results)
