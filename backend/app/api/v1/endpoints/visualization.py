from fastapi import APIRouter

router = APIRouter()


@router.get("/{document_id}")
def get_visualization_data(document_id: int):
    return {"document_id": document_id, "chart": []}
