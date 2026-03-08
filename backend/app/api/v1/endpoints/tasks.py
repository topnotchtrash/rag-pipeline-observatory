from fastapi import APIRouter

router = APIRouter()


@router.get("/{task_id}")
def get_task_status(task_id: str):
    return {"task_id": task_id, "status": "pending"}
