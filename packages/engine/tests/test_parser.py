import pytest
from inkengine.parser import _guess_section, _classify_paragraph, parse_docx
from inkgrid_shared.enums import SectionType
from docx import Document


def test_guess_abstract():
    assert _guess_section("摘要") == SectionType.ABSTRACT_HEADING


def test_guess_keywords():
    assert _guess_section("关键词：论文") == SectionType.KEYWORDS


def test_guess_body():
    assert _guess_section("这是一个普通段落") == SectionType.BODY_TEXT


def test_guess_chapter_heading():
    assert _guess_section("参考文献") == SectionType.CHAPTER_HEADING
    assert _guess_section("致谢") == SectionType.CHAPTER_HEADING
    assert _guess_section("前言") == SectionType.CHAPTER_HEADING


def test_guess_heading_1():
    assert _guess_section("1 材料与方法") == SectionType.HEADING_1
    assert _guess_section("一、研究背景") == SectionType.HEADING_1


def test_guess_heading_2():
    assert _guess_section("1.1 仪器") == SectionType.HEADING_2


def test_guess_heading_3():
    assert _guess_section("1.1.1 药品与试剂") == SectionType.HEADING_3


def test_guess_english_abstract():
    assert _guess_section("Abstract") == SectionType.ENGLISH_ABSTRACT_HEADING
    assert _guess_section("ABSTRACT") == SectionType.ENGLISH_ABSTRACT_HEADING


def test_guess_english_keywords():
    assert _guess_section("Keywords: paper") == SectionType.ENGLISH_KEYWORDS


def test_guess_caption():
    assert _guess_section("图1 实验结果") == SectionType.CAPTION
    assert _guess_section("Table 1 Results") == SectionType.CAPTION


def test_guess_ref_entry():
    assert _guess_section("[1] Author, Title, Journal, 2020") == SectionType.REFERENCE_BODY


def test_classify_backward_compat():
    """确保 _classify_paragraph 向后兼容"""
    assert _classify_paragraph("摘要") == SectionType.ABSTRACT_HEADING
    assert _classify_paragraph("正文段落") == SectionType.BODY_TEXT


def test_parse_docx_basic(tmp_path):
    doc = Document()
    doc.add_paragraph("测试标题")
    doc.add_paragraph("正文段落。")
    fp = tmp_path / "test.docx"
    doc.save(str(fp))
    paper = parse_docx(fp)
    assert paper.filename == "test.docx"
    assert len(paper.sections) >= 1
