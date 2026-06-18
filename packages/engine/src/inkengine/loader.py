"""规则加载器"""
import yaml
from pathlib import Path
from inkgrid_shared.enums import FontSize, Alignment, SectionType
from inkgrid_shared.models import FontSpec, ParagraphSpec, SectionRule, FormatRules

# 使用 __file__ 的绝对路径推算 resources/rules 目录
# __file__ = packages/engine/src/inkengine/loader.py
# .parent = src/inkengine → .parent.parent.parent = packages/engine/
_RULES_DIR = Path(__file__).resolve().parent.parent.parent / "resources" / "rules"

# 备选: 若上述路径不存，尝试从工作目录推算
if not _RULES_DIR.exists():
    _RULES_DIR = Path.cwd() / "packages" / "engine" / "resources" / "rules"
if not _RULES_DIR.exists():
    # 最后兜底: 从 PYTHONPATH 查找
    import os
    for base in os.environ.get("PYTHONPATH", "").split(os.pathsep):
        candidate = Path(base).parent.parent / "resources" / "rules"
        if candidate.exists():
            _RULES_DIR = candidate.resolve()
            break

RULES_DIR = _RULES_DIR

# 学校名称映射
SCHOOL_NAME_MAP: dict[str, str] = {
    "国标默认": "gb7713.yaml",
    "gb7713": "gb7713.yaml",
    "default": "gb7713.yaml",
    "遵义医科大学": "zunyi.yaml",
    "zunyi": "zunyi.yaml",
}

DISPLAY_SCHOOLS = ["国标默认", "遵义医科大学"]


def load_format_rule(school: str) -> FormatRules:
    """根据学校名称或键名加载格式规则"""
    filename = SCHOOL_NAME_MAP.get(school, "gb7713.yaml")
    path = RULES_DIR / filename
    if not path.exists():
        path = RULES_DIR / "gb7713.yaml"
    if not path.exists():
        raise FileNotFoundError(
            f"规则文件不存在: {path}\n"
            f"已检查目录: {RULES_DIR}\n"
            f"当前工作目录: {Path.cwd()}"
        )

    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f)

    rules = FormatRules(school=data.get("school", school), source=data.get("source", ""))
    for key, raw in data.get("sections", {}).items():
        try:
            section_key = SectionType(key)
        except ValueError:
            continue
        cf = raw.get("chinese_font", {})
        chinese_font = FontSpec(
            name=cf.get("name", "宋体"),
            size=FontSize(cf.get("size", "小四")),
            bold=cf.get("bold", False),
            italic=cf.get("italic", False),
        )
        wf = raw.get("western_font", raw.get("chinese_font", {}))
        western_font = FontSpec(
            name=wf.get("name", "Times New Roman"),
            size=FontSize(wf.get("size", "小四")),
            bold=wf.get("bold", False),
            italic=wf.get("italic", False),
        )
        pg = raw.get("paragraph", {})
        paragraph = ParagraphSpec(
            alignment=Alignment(pg.get("alignment", "两端对齐")),
            first_line_indent=pg.get("first_line_indent", "2字符"),
            line_spacing=pg.get("line_spacing", "1.5倍"),
            space_before=pg.get("space_before", "0行"),
            space_after=pg.get("space_after", "0行"),
        )
        rules.rules[section_key] = SectionRule(
            section_type=section_key,
            description=raw.get("description", ""),
            chinese_font=chinese_font,
            western_font=western_font,
            paragraph=paragraph,
        )
    return rules


def get_school_list() -> list[str]:
    """返回去重的学校展示名称列表"""
    return DISPLAY_SCHOOLS
