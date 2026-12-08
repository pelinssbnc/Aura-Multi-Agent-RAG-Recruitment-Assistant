from pydantic import BaseModel


class DocumentResponse(BaseModel):
    filename: str
    document_type: str
    text: str
    chunk_count: int
    message: str = ""
    duration_ms: float | None = None