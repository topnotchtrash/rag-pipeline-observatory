from fastapi import APIRouter

from app.api.v1.endpoints import chunks, documents, health, processing, tasks, visualization

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(documents.router, prefix="/documents", tags=["documents"])
api_router.include_router(processing.router, prefix="/processing", tags=["processing"])
api_router.include_router(chunks.router, prefix="/chunks", tags=["chunks"])
api_router.include_router(visualization.router, prefix="/visualization", tags=["visualization"])
api_router.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
