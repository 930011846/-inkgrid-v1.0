import yaml
from pathlib import Path
from inkgrid_shared.enums import FontSize, Alignment, SectionType
from inkgrid_shared.models import FontSpec, ParagraphSpec, SectionRule, FormatRules


def _parse_font(data: dict) -> FontSpec:
    return FontSpec(
        name=data["name"],
        size=FontSize(data["size"]),
        bold=data.get("bold", False),
        italic=data.get("italic", False),
    )


def _parse_paragraph(data: dict) -> ParagraphSpec:
    return ParagraphSpec(
        alignment=Alignment(data.get("alignment", "两端对齐")),
        first_line_indent=data.get("first_line_indent", "0字符"),
        line_spacing=data.get("line_spacing", "1.5倍"),
        space_before=data.get("space_before", "0行"),
        space_after=data.get("space_after", "0行"),
    )


def load_rules(filepath: Path) -> FormatRules:
    with open(filepath, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    rules = FormatRules(school=data["school"], source=data.get("source", ""))
    for key, section_data in data.get("sections", {}).items():
        try:
            section_type = SectionType(key)
        except ValueError:
            continue
        rule = SectionRule(
            section_type=section_type,
            chinese_font=_parse_font(section_data.get("chinese_font", section_data.get("western_font", {}))),
            western_font=_parse_font(section_data.get("western_font", section_data.get("chinese_font", {}))),
            paragraph=_parse_paragraph(section_data.get("paragraph", {})),
            description=section_data.get("description", ""),
        )
        rules.rules[section_type] = rule
    return rules


def list_available_rules(rules_dir: Path) -> list[FormatRules]:
    results = []
    for yaml_file in sorted(rules_dir.glob("*.yaml")):
        results.append(load_rules(yaml_file))
    return results


def get_rules_for_school(school: str, rules_dir: Path) -> FormatRules | None:
    for rules in list_available_rules(rules_dir):
        if rules.school == school or school in rules.school:
            return rules
    return None
