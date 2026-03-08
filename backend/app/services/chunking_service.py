from app.chunking.fixed_size import FixedSizeChunker


class ChunkingService:
    def __init__(self) -> None:
        self.default_chunker = FixedSizeChunker(chunk_size=500, overlap=50)

    def chunk_text(self, text: str) -> list[str]:
        return self.default_chunker.chunk(text)
