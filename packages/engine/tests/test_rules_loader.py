from inkgrid_shared.enums import SectionType
from inkengine.rules_loader import load_rules, list_available_rules

def test_load_gb7713(rules_dir):
    rules = load_rules(rules_dir / "gb7713.yaml")
    assert rules.school == "国标默认"
    assert SectionType.PAPER_TITLE in rules.rules
    assert rules.rules[SectionType.PAPER_TITLE].chinese_font.name == "黑体"

def test_load_zunyi(rules_dir):
    rules = load_rules(rules_dir / "zunyi.yaml")
    assert rules.school == "遵义医科大学"
    assert SectionType.BODY_TEXT in rules.rules

def test_list_available(rules_dir):
    available = list_available_rules(rules_dir)
    assert len(available) >= 2
