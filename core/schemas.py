from pydantic import BaseModel
from typing import List, Optional, Any


class UploadResponse(BaseModel):
    message: str
    num_chunks: int


class QueryRequest(BaseModel):
    query: str
    top_k: int = 5


class RetrievedChunk(BaseModel):
    text: str
    score: float
    metadata: dict


class QueryResponse(BaseModel):
    query: str
    answer: str
    retrieved_chunks: List[RetrievedChunk]


class HealthResponse(BaseModel):
    status: str
    vector_count: int
    details: Optional[Any] = None
