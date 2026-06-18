import pytest
from inkengine.loader import load_format_rule, get_school_list
from inkgrid_shared.enums import SectionType


def test_load_gb7713():
    rule = load_format_rule("国标默认")
    assert rule.school == "国标默认"
    assert SectionType.BODY_TEXT in rule.rules
    assert rule.rules[SectionType.BODY_TEXT].chinese_font.name == "宋体"


def test_load_zunyi():
    rule = load_format_rule("遵义医科大学")
    assert rule.school == "遵义医科大学"
    # 基础章节类型
    assert SectionType.HEADING_1 in rule.rules
    assert SectionType.BODY_TEXT in rule.rules
    assert SectionType.CHAPTER_HEADING in rule.rules
    # 英文摘要
    assert SectionType.ENGLISH_TITLE in rule.rules
    assert SectionType.ENGLISH_ABSTRACT_HEADING in rule.rules
    assert SectionType.ENGLISH_ABSTRACT_BODY in rule.rules
    assert SectionType.ENGLISH_KEYWORDS in rule.rules
    # 参考文献/致谢
    assert SectionType.REFERENCE_BODY in rule.rules
    assert SectionType.THANKS_BODY in rule.rules
    # 字体规则验证
    heading_1 = rule.rules[SectionType.HEADING_1]
    assert heading_1.chinese_font.name == "黑体"
    assert heading_1.chinese_font.size.value == "四号"
    assert heading_1.western_font.name == "Times New Roman"
    # 章级标题
    chapter = rule.rules[SectionType.CHAPTER_HEADING]
    assert chapter.chinese_font.name == "黑体"
    assert chapter.chinese_font.size.value == "小二"
    # 正文
    body = rule.rules[SectionType.BODY_TEXT]
    assert body.chinese_font.name == "宋体"
    assert body.chinese_font.size.value == "五号"


def test_school_list():
    schools = get_school_list()
    assert "国标默认" in schools
    assert "遵义医科大学" in schools
