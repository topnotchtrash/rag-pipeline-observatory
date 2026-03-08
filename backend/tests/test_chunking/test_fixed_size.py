from app.chunking.fixed_size import FixedSizeChunker


def test_fixed_size_chunker():
    chunker = FixedSizeChunker(chunk_size=4, overlap=0)
    assert chunker.chunk('abcdefgh') == ['abcd', 'efgh']
