from app.chunking.base import BaseChunker


class SemanticChunker(BaseChunker):
    def chunk(self, text: str) -> list[str]:
        return [segment.strip() for segment in text.split("

") if segment.strip()]
