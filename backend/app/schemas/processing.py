from pydantic import BaseModel


class ProcessRequest(BaseModel):
    document_id: int
    strategy: str = "fixed_size"


class ProcessResponse(BaseModel):
    task_id: str
    status: str
