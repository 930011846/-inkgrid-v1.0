"""格式应用器 — 应用格式规则到 docx 文件，生成差异报告

注意事项:
- 页眉页脚分节处理: python-docx 的 section 级别操作在 v2 暂不深入实现。
  分节符/首页不同/奇偶页不同存在优先级覆盖关系，后续版本单独处理。
"""
from pathlib import Path
import shutil
from lxml import etree
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from inkgrid_shared.enums import FontSize
from inkgrid_shared.models import FormatRules, DiffItem, DiffResult
from inkengine.parser import _classify_paragraph

REVERSE_ALIGNMENT = {
    "左对齐": WD_ALIGN_PARAGRAPH.LEFT,
    "居中": WD_ALIGN_PARAGRAPH.CENTER,
    "右对齐": WD_ALIGN_PARAGRAPH.RIGHT,
    "两端对齐": WD_ALIGN_PARAGRAPH.JUSTIFY,
}

# Word XML namespace for east-asia font
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def _set_east_asian_font(run, font_name: str) -> None:
    """设置中文字体 (w:eastAsia)。仅设置 run.font.name 对中文无效。"""
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(f"{{{W_NS}}}rFonts")
    if rFonts is None:
        rFonts = etree.SubElement(rPr, f"{{{W_NS}}}rFonts")
    rFonts.set(f"{{{W_NS}}}eastAsia", font_name)


def _apply_indent_twips(para, chars: float, font_size_pt: float) -> None:
    """将首行缩进字符数换算为磅值 (Twips)。
    1 字符宽度 ≈ 当前字号磅值，例: 2 字符 × 12pt 小四 = 24pt 缩进。
    """
    indent_pt = chars * font_size_pt
    para.paragraph_format.first_line_indent = Pt(indent_pt)


def apply_format(input_path: str | Path, output_path: str | Path, rules: FormatRules) -> DiffResult:
    shutil.copy2(str(input_path), str(output_path))
    doc = Document(str(output_path))
    items: list[DiffItem] = []
    hints: list[str] = []

    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            continue
        section_type = _classify_paragraph(text)
        section_rule = rules.rules.get(section_type)
        if section_rule is None:
            continue

        new_font = section_rule.chinese_font
        font_size_pt = FontSize.to_pt(new_font.size)

        for run in para.runs:
            old_name = run.font.name or ""

            # 1. Western font (ASCII)
            run.font.name = new_font.name
            # 2. East-Asian font (中文) — 关键: 必须设置 w:eastAsia
            _set_east_asian_font(run, new_font.name)

            run.font.size = Pt(font_size_pt)
            run.font.bold = new_font.bold

            if old_name and old_name != new_font.name:
                items.append(DiffItem(
                    section_type=section_type, field="font",
                    before=old_name, after=new_font.name,
                ))

        # Alignment
        old_align_val = para.paragraph_format.alignment
        new_align = REVERSE_ALIGNMENT.get(
            section_rule.paragraph.alignment.value,
            WD_ALIGN_PARAGRAPH.JUSTIFY,
        )
        para.paragraph_format.alignment = new_align
        if old_align_val is not None and old_align_val != new_align:
            items.append(DiffItem(
                section_type=section_type, field="alignment",
                before=str(old_align_val), after=str(new_align),
            ))

        # First-line indent: 使用磅值而非 Cm，确保不同字号下缩进一致
        indent_str = section_rule.paragraph.first_line_indent
        if "字符" in indent_str:
            chars = float(indent_str.replace("字符", ""))
            _apply_indent_twips(para, chars, font_size_pt)

    # 4. 目录域: python-docx 无法自动更新 Word 域，提示用户手动更新
    hints.append(
        "排版完成后请在 Word 中按 Ctrl+A 全选，再按 F9 更新所有域（目录、页码等）"
    )

    doc.save(str(output_path))
    return DiffResult(items=items, total_changes=len(items), post_processing_hints=hints)
