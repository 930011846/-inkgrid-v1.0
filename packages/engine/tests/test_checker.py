from inkengine.checker import check_compliance
from inkgrid_shared.enums import SectionType, CheckStatus
from inkgrid_shared.models import Paper, FormatRules, PaperSection


def test_empty_paper_fails():
    paper = Paper(filename='test.docx')
    result = check_compliance(paper, FormatRules(school='test', source='test'))
    assert result.failed > 0


def test_paper_with_all_sections():
    paper = Paper(filename='test.docx', sections=[
        PaperSection(section_type=SectionType.PAPER_TITLE, text='t', raw_xml='', page_number=0, paragraph_index=0),
        PaperSection(section_type=SectionType.ABSTRACT_HEADING, text='a', raw_xml='', page_number=0, paragraph_index=1),
        PaperSection(section_type=SectionType.ABSTRACT_BODY, text='ab', raw_xml='', page_number=0, paragraph_index=2),
        PaperSection(section_type=SectionType.KEYWORDS, text='k', raw_xml='', page_number=0, paragraph_index=3),
        PaperSection(section_type=SectionType.CHAPTER_HEADING, text='前言', raw_xml='', page_number=0, paragraph_index=4),
        PaperSection(section_type=SectionType.BODY_TEXT, text='bt', raw_xml='', page_number=0, paragraph_index=5),
        PaperSection(section_type=SectionType.REFERENCE_BODY, text='[1] r1', raw_xml='', page_number=0, paragraph_index=6),
        PaperSection(section_type=SectionType.REFERENCE_BODY, text='[2] r2', raw_xml='', page_number=0, paragraph_index=7),
    ])
    result = check_compliance(paper, FormatRules(school='test', source='test'))
    assert result.failed == 0
