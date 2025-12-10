from typing import List
from core.openai_client import client
from core.config import settings


async def embed_texts(texts: List[str]) -> List[List[float]]:
    """
    Explicit embedding API (e.g., for FAISS backend later).
    Not required for Chroma with embedding_function, but kept for extensibility.
    """
    resp = client.embeddings.create(
        model=settings.openai_embedding_model,
        input=texts,
    )
    return [item.embedding for item in resp.data]
