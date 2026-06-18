"""API Schemas — 请求/响应 DTO，与领域模型隔离"""
from pydantic import BaseModel


class UploadResponse(BaseModel):
    task_id: str
    filename: str
    size: int


class TaskStatusResponse(BaseModel):
    task_id: str
    state: str
    progress: int = 0
    error: str = ""


class SchoolItem(BaseModel):
    key: str
    name: str
    source: str


class SchoolListResponse(BaseModel):
    schools: list[SchoolItem]


class DiffEntryResponse(BaseModel):
    section_type: str
    field: str
    before: str
    after: str


class CheckItemResponse(BaseModel):
    name: str
    status: str
    message: str


class TaskResultResponse(BaseModel):
    task_id: str
    state: str
    diff: list[DiffEntryResponse] = []
    check: list[CheckItemResponse] = []
    download_url: str = ""
    post_processing_hints: list[str] = []
