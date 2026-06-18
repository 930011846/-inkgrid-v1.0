from fastapi import APIRouter

router = APIRouter()


@router.get("/export/{task_id}")
async def export_result(task_id: str, format: str = "docx"):
    return {"task_id": task_id, "format": format, "message": "export endpoint"}
