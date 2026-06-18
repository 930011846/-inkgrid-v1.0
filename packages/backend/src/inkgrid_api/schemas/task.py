from pydantic import BaseModel
from inkgrid_shared.enums import TaskStatus


class TaskStatusResponse(BaseModel):
    task_id: str
    status: TaskStatus
    progress: int = 0
    stage: str = ""
    error: str = ""
