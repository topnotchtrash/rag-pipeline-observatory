from pydantic import BaseModel


class DocumentBase(BaseModel):
    filename: str


class DocumentRead(DocumentBase):
    id: int

    class Config:
        from_attributes = True
