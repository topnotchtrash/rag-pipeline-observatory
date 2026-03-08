from pydantic import BaseModel


class VisualizationResponse(BaseModel):
    document_id: int
    chart: list[dict]
