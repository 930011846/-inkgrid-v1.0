from inkgrid_shared.enums import FontSize, Alignment, SectionType, CheckStatus, TaskStatus

def test_font_size_values():
    assert FontSize.ER_HAO.value == "二号"
    assert FontSize.XIAO_SI.value == "小四"

def test_font_size_from_pt():
    assert FontSize.from_pt(14) == FontSize.SI_HAO
    assert FontSize.from_pt(12) == FontSize.XIAO_SI

def test_alignment_values():
    assert Alignment.CENTER.value == "居中"
    assert Alignment.JUSTIFY.value == "两端对齐"

def test_section_type_values():
    assert SectionType.PAPER_TITLE.value == "paper_title"
    assert SectionType.BODY_TEXT.value == "body_text"

def test_task_status():
    assert TaskStatus.PENDING.value == "pending"
    assert TaskStatus.COMPLETED.value == "completed"
