from app.core.celery_app import celery_app


@celery_app.task(name="app.tasks.process_document")
def process_document_task(document_id: int) -> dict:
    return {"document_id": document_id, "status": "processed"}
