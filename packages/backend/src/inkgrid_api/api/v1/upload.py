from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from pathlib import Path
from inkgrid_api.schemas.paper import (
    UploadResponse, TaskStatusResponse, TaskResultResponse,
)
from inkgrid_api.services.format_service import upload_and_start, get_task_status

router = APIRouter(prefix="/papers", tags=["papers"])


@router.post("/upload", response_model=UploadResponse)
async def upload_paper(
    file: UploadFile = File(...),
    school: str = Form(default="国标默认"),
):
    if not file.filename or not file.filename.endswith(".docx"):
        raise HTTPException(status_code=400, detail="仅支持 .docx 文件")
    result = await upload_and_start(file, school)
    return UploadResponse(**result)


@router.get("/tasks/{task_id}", response_model=TaskStatusResponse)
async def task_status(task_id: str):
    result = get_task_status(task_id)
    return TaskStatusResponse(
        task_id=result["task_id"],
        state=result["state"],
        progress=result.get("progress", 0),
        error=result.get("error", ""),
    )


@router.get("/tasks/{task_id}/result", response_model=TaskResultResponse)
async def task_result(task_id: str):
    result = get_task_status(task_id)
    if result["state"] not in ("completed", "failed"):
        raise HTTPException(status_code=425, detail="任务尚未完成，请等待")
    return TaskResultResponse(
        task_id=result["task_id"],
        state=result["state"],
        diff=result.get("diff", []),
        check=result.get("check", []),
        download_url=f"/api/v1/papers/tasks/{task_id}/download",
        post_processing_hints=result.get("post_processing_hints", []),
    )


@router.get("/tasks/{task_id}/download")
async def download_result(task_id: str):
    result = get_task_status(task_id)
    path = result.get("download_path", "")
    if not path or not Path(path).exists():
        raise HTTPException(status_code=404, detail="排版文件不存在或已被清理")
    original_name = Path(path).name
    return FileResponse(
        path,
        filename=f"排版完成_{original_name}",
        media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )
