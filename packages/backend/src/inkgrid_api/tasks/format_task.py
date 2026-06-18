from pathlib import Path
from ...core.celery_app import celery_app
from inkgrid_shared.enums import TaskStatus


@celery_app.task(bind=True)
def format_paper_task(self, input_path: str, school: str, output_dir: str):
    self.update_state(state="PROCESSING", meta={"stage": "读取论文", "progress": 10})
    try:
        from inkengine.rules_loader import get_rules_for_school
        from inkgrid_api.core.config import settings
        from inkgrid_api.services.format_service import run_format

        rules = get_rules_for_school(school, settings.rules_dir)
        if not rules:
            return {"status": "failed", "error": f"未知标准: {school}"}

        self.update_state(state="PROCESSING", meta={"stage": "分析结构", "progress": 30})
        result = run_format(Path(input_path), rules, Path(output_dir) / "formatted.docx")

        self.update_state(state="PROCESSING", meta={"stage": "完成", "progress": 100})
        return {"status": "completed", **result}
    except Exception as e:
        return {"status": "failed", "error": str(e)}
