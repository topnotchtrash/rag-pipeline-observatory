from app.core.celery_app import celery_app


@celery_app.task(name="app.tasks.generate_metadata")
def generate_metadata_task(document_id: int) -> dict:
    return {"document_id": document_id, "metadata": {}}
