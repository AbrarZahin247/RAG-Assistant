from typing import List
from db.vectorstore import semantic_search
from core.schemas import QueryResponse, RetrievedChunk
from core.openai_client import client
from core.config import settings


SYSTEM_PROMPT = """
You are a helpful assistant that answers questions using the provided context.
Use ONLY the information from the context when possible.
If the answer is not in the context, say you don't know instead of hallucinating.
"""


def build_context(chunks: List[dict]) -> str:
    context_parts = []
    for c in chunks:
        meta = c.get("metadata", {})
        source = meta.get("source", "unknown")
        page = meta.get("page", "N/A")
        context_parts.append(
            f"[Source: {source}, Page: {page}]\n{c['text']}"
        )
    return "\n\n---\n\n".join(context_parts)


async def answer_query(query: str, top_k: int = 5) -> QueryResponse:
    retrieved = semantic_search(query, top_k=top_k)

    if not retrieved:
        return QueryResponse(
            query=query,
            answer="I don't have any documents ingested yet or I couldn't find relevant information.",
            retrieved_chunks=[],
        )

    context = build_context(retrieved)

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion: {query}",
        },
    ]

    completion = client.chat.completions.create(
        model=settings.openai_chat_model,
        messages=messages,
        temperature=0.2,
    )

    answer = completion.choices[0].message.content

    retr_chunks = [
        RetrievedChunk(
            text=item["text"],
            score=item["score"],
            metadata=item["metadata"],
        )
        for item in retrieved
    ]

    return QueryResponse(
        query=query,
        answer=answer,
        retrieved_chunks=retr_chunks,
    )
