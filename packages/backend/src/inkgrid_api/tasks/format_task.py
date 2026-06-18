"""排版异步任务"""
from pathlib import Path
from celery.utils.log import get_task_logger
from inkgrid_shared.enums import TaskStatus
from inkengine import apply_format, parse_docx, check_compliance, load_format_rule
from inkgrid_api.tasks.celery_app import celery_app
from inkgrid_api.core.config import UPLOAD_DIR

logger = get_task_logger(__name__)


@celery_app.task(bind=True, name="format_paper")
def format_paper(self, file_path: str, school: str) -> dict:
    task_id = self.request.id
    input_path = Path(file_path)
    output_dir = UPLOAD_DIR / "output" / task_id
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / input_path.name

    self.update_state(state="PROCESSING", meta={"progress": 10})
    logger.info(f"[{task_id}] 开始排版: {input_path.name}")

    try:
        rule = load_format_rule(school)
        self.update_state(state="PROCESSING", meta={"progress": 30})
        diff_result = apply_format(str(input_path), str(output_path), rule)
        self.update_state(state="PROCESSING", meta={"progress": 70})
        paper = parse_docx(str(output_path))
        check_result = check_compliance(paper, rule)
        self.update_state(state="PROCESSING", meta={"progress": 90})

        return {
            "task_id": task_id,
            "state": TaskStatus.COMPLETED.value,
            "progress": 100,
            "diff": [e.model_dump() for e in diff_result.items],
            "check": [c.model_dump() for c in check_result.items],
            "post_processing_hints": diff_result.post_processing_hints,
            "download_path": str(output_path),
            "original_name": input_path.name,
        }
    except Exception as e:
        logger.error(f"[{task_id}] 排版失败: {e}", exc_info=True)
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
