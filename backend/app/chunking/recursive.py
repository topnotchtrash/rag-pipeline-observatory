from app.chunking.base import BaseChunker


class RecursiveChunker(BaseChunker):
    def chunk(self, text: str) -> list[str]:
        separators = ["

", "
", ". "]
        chunks = [text]
        for sep in separators:
            if len(chunks) == 1 and sep in chunks[0]:
                chunks = [part.strip() for part in chunks[0].split(sep) if part.strip()]
        return chunks
