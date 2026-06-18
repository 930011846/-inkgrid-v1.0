"""墨格 InkGrid — 共享领域模型与基础工具"""
from inkgrid_shared.enums import FontSize, Alignment, CheckStatus, TaskState, PaperSection
from inkgrid_shared.models import (
    FontSpec, ParagraphSpec, SectionRule, FormatRule,
    SectionInfo, Paper, DiffEntry, DiffResult,
    CheckItem, CheckResult, FormatTask,
)
from inkgrid_shared.utils import font_size_to_pt, pt_to_font_size

__all__ = [
    "FontSize", "Alignment", "CheckStatus", "TaskState", "PaperSection",
    "FontSpec", "ParagraphSpec", "SectionRule", "FormatRule",
    "SectionInfo", "Paper", "DiffEntry", "DiffResult",
    "CheckItem", "CheckResult", "FormatTask",
    "font_size_to_pt", "pt_to_font_size",
]
