"""格式应用器 - 按段落粒度应用格式规则，分离中西文字体

核心原则:
1. 禁止修改 Normal 等全局样式，避免样式继承污染
2. 全文档上下文感知分类（_classify_document），再逐段应用规则
3. run 粒度分别设置中西文字体：
   - 中文字体通过 OxmlElement + qn("w:eastAsia") 设置
   - 西文字体通过 run.font.name + w:ascii + w:hAnsi 设置
4. 未匹配规则的段落保留原有格式，不强制覆盖
5. 标题层级严格区分：章级/一级/二级用黑体；三级/正文用宋体
"""
from pathlib import Path
import shutil
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from inkgrid_shared.enums import FontSize, Alignment
from inkgrid_shared.models import FormatRules, DiffItem, DiffResult
from inkengine.parser import _classify_document, _classify_paragraph

REVERSE_ALIGNMENT = {
    "左对齐": WD_ALIGN_PARAGRAPH.LEFT,
    "居中": WD_ALIGN_PARAGRAPH.CENTER,
    "右对齐": WD_ALIGN_PARAGRAPH.RIGHT,
    "两端对齐": WD_ALIGN_PARAGRAPH.JUSTIFY,
    "分散对齐": WD_ALIGN_PARAGRAPH.DISTRIBUTE,
}


def _set_east_asian_font(run, font_name: str) -> None:
    """设置中文字体 (w:eastAsia) — 标准 OxmlElement + qn 写法"""
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:eastAsia"), font_name)


def _set_ascii_font(run, font_name: str) -> None:
    """设置西文字体"""
    run.font.name = font_name
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), font_name)
    rFonts.set(qn("w:hAnsi"), font_name)


def _apply_indent_twips(para, chars: float, font_size_pt: float) -> None:
    indent_pt = chars * font_size_pt
    para.paragraph_format.first_line_indent = Pt(indent_pt)


def _apply_hanging_indent_twips(para, chars: float, font_size_pt: float) -> None:
    indent_pt = chars * font_size_pt
    para.paragraph_format.left_indent = Pt(indent_pt)
    para.paragraph_format.first_line_indent = Pt(-indent_pt)


def _parse_line_spacing(spacing_str: str) -> tuple:
    import re
    s = spacing_str.strip()
    if "固定值" in s or "exact" in s.lower():
        m = re.search(r'(\d+(?:\.\d+)?)', s)
        if m:
            return ('exact', float(m.group(1)))
    if "单倍" in s or s == "1.0倍":
        return ('multiple', 1.0)
    if "1.5倍" in s:
        return ('multiple', 1.5)
    if "双倍" in s or s == "2.0倍":
        return ('multiple', 2.0)
    m = re.search(r'(\d+(?:\.\d+)?)', s)
    if m:
        return ('multiple', float(m.group(1)))
    return ('multiple', 1.5)


def apply_format(input_path: str | Path, output_path: str | Path, rules: FormatRules) -> DiffResult:
    """应用格式规则 — 全文档上下文分类 + 逐段排版"""
    shutil.copy2(str(input_path), str(output_path))
    doc = Document(str(output_path))
    items: list[DiffItem] = []
    hints: list[str] = []

    # 预分类：全文档上下文感知（解决标题识别问题）
    paragraphs = list(doc.paragraphs)
    classified = _classify_document(paragraphs)

    for para, (text, section_type) in zip(paragraphs, classified):
        if not text:
            continue

        section_rule = rules.rules.get(section_type)
        if section_rule is None:
            continue

        chinese_font = section_rule.chinese_font
        western_font = section_rule.western_font
        chinese_size_pt = FontSize.to_pt(chinese_font.size)
        western_size_pt = FontSize.to_pt(western_font.size)

        # === 字体设置 (run 粒度) ===
        for run in para.runs:
            old_ascii = run.font.name or ""
            _set_ascii_font(run, western_font.name)
            run.font.size = Pt(western_size_pt)
            run.font.bold = western_font.bold
            run.font.italic = western_font.italic
            _set_east_asian_font(run, chinese_font.name)

            if old_ascii and old_ascii != western_font.name:
                items.append(DiffItem(
                    section_type=section_type,
                    field="font",
                    before=old_ascii,
                    after=f"{chinese_font.name}(中) / {western_font.name}(西)",
                ))

        # === 段落格式 ===
        pg = section_rule.paragraph

        old_align = para.paragraph_format.alignment
        new_align = REVERSE_ALIGNMENT.get(pg.alignment.value, WD_ALIGN_PARAGRAPH.JUSTIFY)
        para.paragraph_format.alignment = new_align
        if old_align is not None and old_align != new_align:
            items.append(DiffItem(
                section_type=section_type, field="alignment",
                before=str(old_align), after=str(new_align),
            ))

        ls_mode, ls_val = _parse_line_spacing(pg.line_spacing)
        if ls_mode == 'exact':
            para.paragraph_format.line_spacing = Pt(ls_val)
            para.paragraph_format.line_spacing_rule = WD_LINE_SPACING.EXACTLY
        else:
            para.paragraph_format.line_spacing = ls_val

        indent_str = pg.first_line_indent
        if indent_str and indent_str != "0字符":
            if "悬挂" in indent_str:
                chars = float(indent_str.replace("悬挂缩进", "").replace("字符", "").strip())
                _apply_hanging_indent_twips(para, chars, chinese_size_pt)
            elif "字符" in indent_str:
                chars = float(indent_str.replace("字符", "").strip())
                _apply_indent_twips(para, chars, chinese_size_pt)

        import re
        if pg.space_before and pg.space_before != "0行":
            m = re.search(r'(\d+(?:\.\d+)?)', pg.space_before)
            if m:
                para.paragraph_format.space_before = Pt(float(m.group(1)) * chinese_size_pt)
        if pg.space_after and pg.space_after != "0行":
            m = re.search(r'(\d+(?:\.\d+)?)', pg.space_after)
            if m:
                para.paragraph_format.space_after = Pt(float(m.group(1)) * chinese_size_pt)

    hints.append(
        "排版完成后请在 Word 中按 Ctrl+A 全选，再按 F9 更新所有域（目录、页码等）"
    )

    doc.save(str(output_path))
    return DiffResult(items=items, total_changes=len(items), post_processing_hints=hints)
