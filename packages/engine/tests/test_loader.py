import pytest
from inkengine.loader import load_format_rule, get_school_list
from inkgrid_shared.enums import SectionType


def test_load_gb7713():
    rule = load_format_rule('国标默认')
    assert rule.school == '国标默认'
    assert SectionType.BODY_TEXT in rule.rules
    assert rule.rules[SectionType.BODY_TEXT].chinese_font.name == '宋体'


def test_load_zunyi():
    rule = load_format_rule('遵义医科大学')
    assert rule.school == '遵义医科大学'
    assert SectionType.HEADING_1 in rule.rules


def test_school_list():
    schools = get_school_list()
    assert '国标默认' in schools
    assert '遵义医科大学' in schools
