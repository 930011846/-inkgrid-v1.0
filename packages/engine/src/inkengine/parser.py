"""文档解析器"""
from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from inkgrid_shared.enums import SectionType, Alignment, FontSize
from inkgrid_shared.models import FontSpec, ParagraphSpec, PaperSection, Paper

ALIGNMENT_MAP = {
    WD_ALIGN_PARAGRAPH.LEFT: Alignment.LEFT,
    WD_ALIGN_PARAGRAPH.CENTER: Alignment.CENTER,
    WD_ALIGN_PARAGRAPH.RIGHT: Alignment.RIGHT,
    WD_ALIGN_PARAGRAPH.JUSTIFY: Alignment.JUSTIFY,
}


def _guess_section(text: str, _prev: SectionType | None = None) -> SectionType:
    t = text.strip().lower()
    if '摘要' in t and len(t) <= 6:
        return SectionType.ABSTRACT_HEADING
    if '关键词' in t and len(t) <= 8:
        return SectionType.KEYWORDS
    if '参考文献' in t and len(t) <= 10:
        return SectionType.REFERENCE
    return SectionType.BODY_TEXT


# Keep original name for backwards compatibility with formatter
_classify_paragraph = _guess_section


def parse_docx(path: str | Path) -> Paper:
    doc = Document(str(path))
    filename = Path(path).name
    sections: list[PaperSection] = []
    para_index = 0
    for para in doc.paragraphs:
        text = para.text.strip()
        if not text:
            para_index += 1
            continue
        section_type = _guess_section(text)
        font = FontSpec(name='宋体', size=FontSize.XIAO_SI)
        align = Alignment.JUSTIFY
        if para.paragraph_format.alignment is not None:
            align = ALIGNMENT_MAP.get(para.paragraph_format.alignment, Alignment.JUSTIFY)
        if para.runs:
            run = para.runs[0]
            font_name = run.font.name or '宋体'
            font_size = run.font.size
            if font_size:
                try:
                    size_pt = font_size / 12700
                    size = FontSize.from_pt(size_pt)
                except Exception:
                    size = FontSize.XIAO_SI
            else:
                size = FontSize.XIAO_SI
            font = FontSpec(name=font_name, size=size, bold=bool(run.font.bold))
        sections.append(PaperSection(
            section_type=section_type,
            text=text,
            raw_xml=para._element.xml,
            page_number=0,
            paragraph_index=para_index,
            current_font=font,
            current_paragraph=ParagraphSpec(alignment=align),
        ))
        para_index += 1
    return Paper(
        filename=filename,
        page_count=max(1, para_index // 30 + 1),
        word_count=sum(len(s.text) for s in sections),
        sections=sections,
    )
