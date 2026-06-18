import pytest
from inkengine.parser import _guess_section, parse_docx
from inkgrid_shared.enums import SectionType
from docx import Document


def test_guess_abstract():
    assert _guess_section('摘要') == SectionType.ABSTRACT_HEADING


def test_guess_keywords():
    assert _guess_section('关键词：论文') == SectionType.KEYWORDS


def test_guess_body():
    assert _guess_section('这是一个普通段落') == SectionType.BODY_TEXT


def test_guess_reference():
    assert _guess_section('参考文献') == SectionType.REFERENCE


def test_parse_docx_basic(tmp_path):
    doc = Document()
    doc.add_paragraph('测试标题')
    doc.add_paragraph('正文段落。')
    fp = tmp_path / 'test.docx'
    doc.save(str(fp))
    paper = parse_docx(fp)
    assert paper.filename == 'test.docx'
    assert len(paper.sections) >= 1
