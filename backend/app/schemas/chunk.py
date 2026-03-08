from pydantic import BaseModel


class ChunkRead(BaseModel):
    id: int
    document_id: int
    chunk_index: int
    content: str

    class Config:
        from_attributes = True
