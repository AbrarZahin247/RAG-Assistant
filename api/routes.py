import asyncio
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from fastapi import status

from core.schemas import (
    UploadResponse,
    QueryRequest,
    QueryResponse,
    HealthResponse,
)
from core.config import settings
from db.vectorstore import vector_count
from services.ingestion_service import ingest_pdf_file, ingest_directory
from services.rag_service import answer_query

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
async def health_check():
    count = vector_count()
    return HealthResponse(
        status="ok",
        vector_count=count,
        details={"collection": settings.chroma_collection_name},
    )


@router.post(
    "/upload",
    response_model=UploadResponse,
    status_code=status.HTTP_201_CREATED,
)
async def upload_pdf(
    file: Optional[UploadFile] = File(default=None),
    directory: Optional[str] = Query(default=None),
):
    """
    Either:
      - upload a single PDF file (multipart/form-data)
      - OR specify a directory path (server-side) to ingest all PDFs.
    """

    if not file and not directory:
        raise HTTPException(
            status_code=400,
            detail="Provide either a 'file' or a 'directory' query parameter.",
        )

    total_chunks = 0

    if file:
        if not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are supported.",
            )

        temp_path = Path("uploads")
        temp_path.mkdir(parents=True, exist_ok=True)
        pdf_path = temp_path / file.filename

        # Save file to disk
        with pdf_path.open("wb") as f:
            f.write(await file.read())

        total_chunks = await asyncio.to_thread(ingest_pdf_file, pdf_path)

    elif directory:
        dir_path = Path(directory)
        if not dir_path.exists() or not dir_path.is_dir():
            raise HTTPException(
                status_code=400,
                detail=f"Directory does not exist: {dir_path}",
            )

        total_chunks = await asyncio.to_thread(
            ingest_directory, dir_path
        )

    return UploadResponse(
        message=f"Ingestion completed. Added {total_chunks} chunks.",
        num_chunks=total_chunks,
    )


@router.post("/query", response_model=QueryResponse)
async def query_docs(payload: QueryRequest):
    """
    Perform semantic search and LLM answer generation.
    """
    response = await answer_query(
        query=payload.query,
        top_k=payload.top_k,
    )
    return response
