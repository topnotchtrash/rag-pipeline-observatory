from app.chunking.base import BaseChunker


class FixedSizeChunker(BaseChunker):
    def __init__(self, chunk_size: int = 500, overlap: int = 50) -> None:
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, text: str) -> list[str]:
        if not text:
            return []
        step = max(self.chunk_size - self.overlap, 1)
        return [text[i:i + self.chunk_size] for i in range(0, len(text), step)]
