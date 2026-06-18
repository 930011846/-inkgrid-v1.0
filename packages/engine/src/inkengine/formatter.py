from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from inkgrid_shared.enums import FontSize
from inkgrid_shared.models import FormatRules, SectionRule
from inkengine.parser import _classify_paragraph


def _size_to_pt(size: FontSize) -> Pt:
    mapping = {
        FontSize.CHU_HAO: 42, FontSize.XIAO_CHU: 36, FontSize.YI_HAO: 26,
        FontSize.XIAO_YI: 24, FontSize.ER_HAO: 22, FontSize.XIAO_ER: 18,
        FontSize.SAN_HAO: 16, FontSize.XIAO_SAN: 15, FontSize.SI_HAO: 14,
        FontSize.XIAO_SI: 12, FontSize.WU_HAO: 10.5, FontSize.XIAO_WU: 9,
    }
    return Pt(mapping.get(size, 12))

def _align_map(a: str) -> int:
    return {"左对齐": 0, "居中": 1, "右对齐": 2, "两端对齐": 3}.get(a, 3)


def apply_rule_to_paragraph(para, rule: SectionRule):
    if rule.chinese_font:
        for run in para.runs:
            run.font.name = rule.chinese_font.name
            run.font.size = _size_to_pt(rule.chinese_font.size)
            run.font.bold = rule.chinese_font.bold
            run.font.italic = rule.chinese_font.italic
    if rule.paragraph:
        pf = para.paragraph_format
        pf.alignment = _align_map(rule.paragraph.alignment.value)
        if rule.paragraph.first_line_indent and "字符" in rule.paragraph.first_line_indent:
            chars = float(rule.paragraph.first_line_indent.replace("字符", ""))
            pf.first_line_indent = Cm(chars * 0.37)
        if rule.paragraph.line_spacing and "倍" in rule.paragraph.line_spacing:
            pf.line_spacing = float(rule.paragraph.line_spacing.replace("倍", ""))


def apply_format(input_path: Path, rules: FormatRules, output_path: Path) -> Path:
    doc = Document(str(input_path))
    for idx, para in enumerate(doc.paragraphs):
        section_type = _classify_paragraph(para, idx)
        rule = rules.rules.get(section_type)
        if rule: apply_rule_to_paragraph(para, rule)
    doc.save(str(output_path))
    return output_path
