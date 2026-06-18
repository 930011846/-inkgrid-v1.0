from inkgrid_shared.enums import SectionType as ST, CheckStatus
from inkgrid_shared.models import Paper, PaperSection
from inkengine.checker import check_compliance

def test_check_empty_paper():
    paper = Paper(filename="empty.docx")
    result = check_compliance(paper)
    assert any(i.status == CheckStatus.FAIL for i in result.items)

def test_check_with_title():
    paper = Paper(filename="test.docx", sections=[
        PaperSection(section_type=ST.PAPER_TITLE, text="标题", raw_xml="", page_number=1, paragraph_index=0),
        PaperSection(section_type=ST.BODY_TEXT, text="正文", raw_xml="", page_number=2, paragraph_index=1),
    ])
    result = check_compliance(paper)
    assert result.passed > 0
