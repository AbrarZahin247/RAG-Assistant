# RAG Pipeline (FastAPI + ChromaDB + OpenAI)
![RAG Pipeline UI](./screenshot.PNG)
This project is a production-oriented Retrieval-Augmented Generation (RAG) pipeline using:

- **FastAPI** for the REST API
- **ChromaDB** as a vector store
- **OpenAI** for embeddings + LLM responses
- **Token-based chunking** (1000 tokens + overlap)

## Features

- Ingest PDFs:
  - via file upload (`/api/upload`)
  - or by specifying a directory on the server
- Chunk text using token-based windows (1000 tokens + overlap)
- Generate OpenAI embeddings and store in **ChromaDB**
- Semantic search over stored chunks
- Retrieval + LLM answer generation
- API endpoints:
  - `GET /api/health`
  - `POST /api/upload`
  - `POST /api/query`
- Minimal web frontend for querying

---

## Setup

1. **Clone the repo (or copy the code)**

   ```bash
   git clone <your-repo-url> rag_app
   cd rag_app

## Creating Virtual Environment
```
python -m venv myenv
source myenv/bin/activate      # on macOS/Linux
myenv\Scripts\activate         # on Windows
```

## Install Dependencies
```
pip install -r requirements.txt
```
## Running the App
from project root
```
uvicorn app:app --reload
```
## URLS
#### FastAPI / API base: http://localhost:8000 
#### Web UI (frontend): http://localhost:8000/