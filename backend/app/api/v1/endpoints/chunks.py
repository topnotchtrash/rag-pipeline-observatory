from fastapi import APIRouter

router = APIRouter()


@router.get("/{document_id}")
def get_chunks(document_id: int):
    return {"document_id": document_id, "items": []}


@router.get("/search/")
def search_chunks(query: str):
    return {"query": query, "results": []}
