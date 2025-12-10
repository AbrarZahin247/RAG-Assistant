from typing import List, Dict, Any
import chromadb
from chromadb.config import Settings as ChromaSettings
from chromadb.utils.embedding_functions import EmbeddingFunction

from core.config import settings
from core.openai_client import client


class OpenAIEmbeddingFunction(EmbeddingFunction):
    """
    Custom embedding function using OpenAI embeddings.
    """

    def __init__(self, model_name: str):
        self.model_name = model_name

    def __call__(self, texts: List[str]) -> List[List[float]]:
        response = client.embeddings.create(
            model=self.model_name,
            input=texts,
        )
        # Keep order
        return [item.embedding for item in response.data]


_embedding_function = OpenAIEmbeddingFunction(
    model_name=settings.openai_embedding_model
)

_chroma_client = chromadb.PersistentClient(
    path=settings.chroma_db_dir,
    settings=ChromaSettings(anonymized_telemetry=False),
)

_collection = _chroma_client.get_or_create_collection(
    name=settings.chroma_collection_name,
    embedding_function=_embedding_function,
)


def add_documents(
    texts: List[str],
    metadatas: List[Dict[str, Any]],
    ids: List[str],
) -> None:
    _collection.add(documents=texts, metadatas=metadatas, ids=ids)


def semantic_search(
    query: str,
    top_k: int = 5,
) -> List[Dict[str, Any]]:
    results = _collection.query(
        query_texts=[query],
        n_results=top_k,
    )

    if not results["documents"]:
        return []

    docs = results["documents"][0]
    metas = results["metadatas"][0]
    distances = results["distances"][0]

    # Chroma uses distance; convert to a score (lower is better).
    out = []
    for doc, meta, dist in zip(docs, metas, distances):
        out.append(
            {
                "text": doc,
                "metadata": meta,
                "score": float(dist),
            }
        )
    return out


def vector_count() -> int:
    return _collection.count()
