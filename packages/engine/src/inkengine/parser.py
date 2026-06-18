from pathlib import Path
from docx import Document
from docx.oxml.ns import qn
from inkgrid_shared.enums import SectionType, FontSize
from inkgrid_shared.models import Paper, PaperSection, FontSpec, ParagraphSpec


def parse_docx(filepath: Path | str) -> Paper:
    filepath = Path(filepath)
    doc = Document(str(filepath))
    sections: list[PaperSection] = []
    para_index = 0
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            para_index += 1
            continue
        section_type = _classify_paragraph(para, para_index)
        current_font = _extract_font(para)
        current_para = _extract_paragraph(para)
        sections.append(PaperSection(
            section_type=section_type, text=text,
            raw_xml=para._element.xml, page_number=0,
            paragraph_index=para_index,
            current_font=current_font, current_paragraph=current_para,
        ))
        para_index += 1
    page_count = max(1, para_index // 30 + 1)
    return Paper(
        filename=filepath.name, page_count=page_count,
        word_count=sum(len(s.text) for s in sections),
        sections=sections,
    )


def _classify_paragraph(para, index: int) -> SectionType:
    style_name = (para.style.name if para.style else "").lower()
    if "heading 1" in style_name: return SectionType.HEADING_1
    if "heading 2" in style_name: return SectionType.HEADING_2
    if "heading 3" in style_name: return SectionType.HEADING_3
    if "title" in style_name: return SectionType.PAPER_TITLE
    if "heading" in style_name and index == 0: return SectionType.PAPER_TITLE
    text = para.text.strip()
    if index == 0: return SectionType.PAPER_TITLE
    if text.startswith("摘要") and len(text) <= 10: return SectionType.ABSTRACT_HEADING
    if text.startswith("关键词") or text.startswith("关键字"): return SectionType.KEYWORDS
    if "参考文献" in text and len(text) <= 10: return SectionType.REFERENCE
    return SectionType.BODY_TEXT


def _extract_font(para) -> FontSpec | None:
    for run in para.runs:
        if run.font.name:
            name = run.font.name
            size_pt = run.font.size
            if size_pt:
                pt_val = size_pt / 12700
                return FontSpec(name=name, size=FontSize.from_pt(pt_val), bold=bool(run.bold), italic=bool(run.italic))
    return None


def _extract_paragraph(para) -> ParagraphSpec | None:
    from inkgrid_shared.enums import Alignment
    pPr = para._element.find(qn("w:pPr"))
    if pPr is None: return None
    indent = pPr.find(qn("w:ind"))
    first_line_indent = "0字符"
    if indent is not None:
        fl = indent.get(qn("w:firstLine"))
        if fl: first_line_indent = f"{int(fl) // 240}字符"
    jc = pPr.find(qn("w:jc"))
    align_map = {"left": "左对齐", "center": "居中", "right": "右对齐", "both": "两端对齐"}
    alignment = align_map.get(jc.get(qn("w:val")), "两端对齐") if jc is not None else "两端对齐"
    return ParagraphSpec(first_line_indent=first_line_indent, alignment=Alignment(alignment))
