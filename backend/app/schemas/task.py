from pydantic import BaseModel


class TaskRead(BaseModel):
    task_id: str
    status: str
