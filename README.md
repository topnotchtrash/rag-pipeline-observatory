# RAG Observatory

Starter scaffold for a FastAPI-based RAG chunking observability backend.

## Quick start

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Run with Docker

```bash
docker compose up --build
```
