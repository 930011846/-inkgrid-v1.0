from inkgrid_shared.enums import FontSize, Alignment, SectionType
from inkgrid_shared.models import FontSpec, ParagraphSpec, SectionRule, Paper, PaperSection

def test_font_spec_creation():
    font = FontSpec(name="\u5b8b\u4f53", size=FontSize.XIAO_SI, bold=False)
    assert font.name == "\u5b8b\u4f53"
    assert font.size == FontSize.XIAO_SI

def test_paragraph_spec_defaults():
    para = ParagraphSpec()
    assert para.alignment == Alignment.JUSTIFY
    assert para.line_spacing == "1.5\u500d"

def test_paper_creation():
    paper = Paper(filename="test.docx", page_count=46)
    assert paper.filename == "test.docx"
    assert paper.sections == []

def test_paper_section():
    sec = PaperSection(
        section_type=SectionType.BODY_TEXT,
        text="\u6b63\u6587\u5185\u5bb9", raw_xml="<w:p/>",
        page_number=1, paragraph_index=0
    )
    assert sec.section_type == SectionType.BODY_TEXT
