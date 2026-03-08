from app.core.celery_app import celery_app


@celery_app.task(name="app.tasks.compute_comparison")
def compute_comparison_task(document_id: int) -> dict:
    return {"document_id": document_id, "comparison": "stub"}
