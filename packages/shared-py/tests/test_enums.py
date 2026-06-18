from inkgrid_shared.enums import FontSize, Alignment, SectionType, CheckStatus, TaskStatus

def test_font_size_values():
    assert FontSize.ER_HAO.value == "\u4e8c\u53f7"
    assert FontSize.XIAO_SI.value == "\u5c0f\u56db"

def test_font_size_from_pt():
    assert FontSize.from_pt(14) == FontSize.SI_HAO
    assert FontSize.from_pt(12) == FontSize.XIAO_SI

def test_alignment_values():
    assert Alignment.CENTER.value == "\u5c45\u4e2d"
    assert Alignment.JUSTIFY.value == "\u4e24\u7aef\u5bf9\u9f50"

def test_section_type_values():
    assert SectionType.PAPER_TITLE.value == "paper_title"
    assert SectionType.BODY_TEXT.value == "body_text"

def test_task_status():
    assert TaskStatus.PENDING.value == "pending"
    assert TaskStatus.COMPLETED.value == "completed"
