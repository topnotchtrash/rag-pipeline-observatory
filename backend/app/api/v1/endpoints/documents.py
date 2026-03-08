from fastapi import APIRouter, UploadFile

router = APIRouter()


@router.get("/")
def list_documents():
    return {"items": []}


@router.post("/")
def upload_document(file: UploadFile):
    return {"filename": file.filename, "status": "uploaded"}


@router.get("/{document_id}")
def get_document(document_id: int):
    return {"id": document_id}


@router.delete("/{document_id}")
def delete_document(document_id: int):
    return {"id": document_id, "deleted": True}
