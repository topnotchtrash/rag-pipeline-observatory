from app.chunking.semantic import SemanticChunker


def test_semantic_chunker():
    chunker = SemanticChunker()
    assert len(chunker.chunk('a

b')) == 2
