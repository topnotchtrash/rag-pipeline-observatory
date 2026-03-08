class QualityService:
    def score(self, chunks: list[str]) -> dict:
        return {"count": len(chunks), "score": 0.0}
