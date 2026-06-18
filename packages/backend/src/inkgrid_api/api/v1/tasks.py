from fastapi import APIRouter
from ...schemas.task import TaskStatusResponse
from inkgrid_shared.enums import TaskStatus

router = APIRouter()


@router.get("/tasks/{task_id}", response_model=TaskStatusResponse)
async def get_task_status(task_id: str):
    return TaskStatusResponse(
        task_id=task_id,
        status=TaskStatus.PENDING,
        progress=0,
        stage="等待处理",
    )


@router.get("/tasks/{task_id}/diff")
async def get_task_diff(task_id: str):
    return {"task_id": task_id, "changes": []}
