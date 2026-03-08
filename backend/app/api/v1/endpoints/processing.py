from fastapi import APIRouter

router = APIRouter()


@router.post("/process")
def process_document():
    return {"status": "queued"}


@router.post("/analyze")
def analyze_document():
    return {"status": "queued"}


@router.post("/compare")
def compare_strategies():
    return {"status": "queued"}
