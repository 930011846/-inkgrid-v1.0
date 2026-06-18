from pydantic import BaseModel


class UploadResponse(BaseModel):
    task_id: str
    filename: str
    file_size: int
    standard: str
    status: str = "pending"
