from app.chunking.recursive import RecursiveChunker


def test_recursive_chunker():
    chunker = RecursiveChunker()
    assert len(chunker.chunk('a. b. c')) >= 1
