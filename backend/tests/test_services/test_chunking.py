from app.services.chunking_service import ChunkingService


def test_chunking_service_returns_chunks():
    service = ChunkingService()
    assert service.chunk_text('hello world')
