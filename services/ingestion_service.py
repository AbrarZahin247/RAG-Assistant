from pathlib import Path
from typing import List, Tuple
from pypdf import PdfReader
import uuid
from core.chunking import chunk_text
from db.vectorstore import add_documents


def extract_text_from_pdf(file_path: Path) -> List[Tuple[int, str]]:
    """
    Returns list of (page_number, text) for each page.
    """
    reader = PdfReader(str(file_path))
    pages = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        if text.strip():
            pages.append((i + 1, text))
    return pages


def ingest_pdf_file(file_path: Path) -> int:
    """
    Extracts text, chunks, and stores in ChromaDB.
    Returns number of chunks added.
    """
    pages = extract_text_from_pdf(file_path)

    all_texts = []
    all_metadatas = []
    all_ids = []

    for page_num, page_text in pages:
        chunks = chunk_text(page_text)
        for idx, chunk in enumerate(chunks):
            doc_id = str(uuid.uuid4())
            all_ids.append(doc_id)
            all_texts.append(chunk)
            all_metadatas.append(
                {
                    "source": str(file_path.name),
                    "page": page_num,
                    "chunk_index": idx,
                }
            )

    if all_texts:
        add_documents(all_texts, all_metadatas, all_ids)

    return len(all_texts)


def ingest_directory(directory_path: Path) -> int:
    """
    Ingest all PDFs in directory (non-recursive).
    Returns total number of chunks added.
    """
    total_chunks = 0
    for path in directory_path.glob("*.pdf"):
        total_chunks += ingest_pdf_file(path)
    return total_chunks
