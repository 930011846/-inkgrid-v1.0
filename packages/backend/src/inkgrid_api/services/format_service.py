"""排版服务 — 业务编排层

支持两种模式：
- 异步: Celery + Redis 可用时，通过消息队列异步处理
- 同步: Redis 不可用时，在当前进程内同步处理（开发/演示环境）
"""
import uuid
import shutil
import tempfile
from pathlib import Path
from fastapi import UploadFile
from inkgrid_api.core.config import UPLOAD_DIR
from inkgrid_shared.enums import TaskStatus
from inkengine import apply_format, parse_docx, check_compliance, load_format_rule

# 内存任务存储 (同步模式用)
_memory_tasks: dict[str, dict] = {}


def _try_celery() -> bool:
    """检测 Celery broker 是否可用"""
    try:
        from inkgrid_api.tasks.celery_app import celery_app
        conn = celery_app.broker_connection()
        conn.ensure_connection(max_retries=1, timeout=2)
        conn.release()
        return True
    except Exception:
        return False


def _process_sync(file_path: str, school: str, task_id: str) -> dict:
    """同步处理排版任务（无 Redis 时使用）"""
    try:
        rule = load_format_rule(school)
        # 使用临时文件作为输出
        output_dir = UPLOAD_DIR / "output" / task_id
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / Path(file_path).name

        diff_result = apply_format(file_path, str(output_path), rule)
        paper = parse_docx(str(output_path))
        check_result = check_compliance(paper, rule)

        return {
            "task_id": task_id,
            "state": TaskStatus.COMPLETED.value,
            "progress": 100,
            "diff": [e.model_dump() for e in diff_result.items],
            "check": [c.model_dump() for c in check_result.items],
            "post_processing_hints": diff_result.post_processing_hints,
            "download_path": str(output_path),
            "original_name": Path(file_path).name,
        }
    except Exception as e:
        return {
            "task_id": task_id,
            "state": TaskStatus.FAILED.value,
            "progress": 0,
            "diff": [],
            "check": [],
            "post_processing_hints": [],
            "download_path": "",
            "error": str(e),
        }


async def upload_and_start(file: UploadFile, school: str) -> dict:
    """保存上传文件并启动排版任务"""
    task_id = uuid.uuid4().hex
    user_dir = UPLOAD_DIR / task_id
    user_dir.mkdir(parents=True, exist_ok=True)
    file_path = user_dir / file.filename
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    file_size = file_path.stat().st_size

    if _try_celery():
        # 异步模式：通过 Celery 处理
        from inkgrid_api.tasks.format_task import format_paper
        task = format_paper.delay(str(file_path), school)
        task_id = task.id
    else:
        # 同步模式：直接处理（无 Redis 环境）
        result = _process_sync(str(file_path), school, task_id)
        _memory_tasks[task_id] = result

    return {"task_id": task_id, "filename": file.filename, "size": file_size}


def get_task_status(task_id: str) -> dict:
    """查询任务状态和结果"""
    # 优先查内存 (同步模式)
    if task_id in _memory_tasks:
        data = _memory_tasks[task_id]
        return {
            "task_id": task_id,
            "state": data["state"],
            "progress": data.get("progress", 100),
            "diff": data.get("diff", []),
            "check": data.get("check", []),
            "download_path": data.get("download_path", ""),
            "post_processing_hints": data.get("post_processing_hints", []),
            "error": data.get("error", ""),
        }

    # 查询 Celery (异步模式)
    from celery.result import AsyncResult
    from inkgrid_api.tasks.format_task import format_paper
    result = AsyncResult(task_id, app=format_paper.app)

    response: dict = {"task_id": task_id, "state": "pending", "progress": 0, "error": ""}

    if result.state == "PROCESSING":
        info = result.info or {}
        response["state"] = "processing"
        response["progress"] = info.get("progress", 0)
    elif result.state == "SUCCESS":
        data = result.result or {}
        response["state"] = data.get("state", "completed")
        response["progress"] = data.get("progress", 100)
        response["diff"] = data.get("diff", [])
        response["check"] = data.get("check", [])
        response["download_path"] = data.get("download_path", "")
        response["post_processing_hints"] = data.get("post_processing_hints", [])
    elif result.state == "FAILURE":
        response["state"] = "failed"
        error_info = result.info
        response["error"] = str(error_info) if error_info else "未知错误"

    return response
