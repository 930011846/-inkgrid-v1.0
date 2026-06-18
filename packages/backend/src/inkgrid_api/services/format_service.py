"""排版服务 — 业务编排层"""
import uuid
import shutil
from pathlib import Path
from fastapi import UploadFile
from inkgrid_api.core.config import UPLOAD_DIR
from inkgrid_api.tasks.format_task import format_paper

async def upload_and_start(file: UploadFile, school: str) -> dict:
    task_id = uuid.uuid4().hex
    user_dir = UPLOAD_DIR / task_id
    user_dir.mkdir(parents=True, exist_ok=True)
    file_path = user_dir / file.filename
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    task = format_paper.delay(str(file_path), school)
    return {"task_id": task.id, "filename": file.filename, "size": file_path.stat().st_size}

def get_task_status(task_id: str) -> dict:
    from celery.result import AsyncResult
    result = AsyncResult(task_id, app=format_paper.app)
    response = {"task_id": task_id, "state": "pending", "progress": 0, "error": ""}

    if result.state == "PROCESSING":
        info = result.info or {}
        response["state"] = "processing"
        response["progress"] = info.get("progress", 0)
    elif result.state == "SUCCESS":
        data = result.result
        response["state"] = data.get("state", "completed")
        response["progress"] = data.get("progress", 100)
        response["diff"] = data.get("diff", [])
        response["check"] = data.get("check", [])
        response["download_path"] = data.get("download_path", "")
    elif result.state == "FAILURE":
        response["state"] = "failed"
        response["error"] = str(result.info)

    return response
