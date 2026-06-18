from pathlib import Path
from inkgrid_shared.models import FormatRules
from inkengine.loader import load_format_rule, get_school_list


def get_rules_dir() -> Path:
    return Path(__file__).parent.parent.parent.parent / "engine" / "resources" / "rules"


def get_available_standards() -> list[FormatRules]:
    results = []
    for school in ["国标默认", "遵义医科大学"]:
        try:
            results.append(load_format_rule(school))
        except Exception:
            pass
    return results


def resolve_rules(school: str) -> FormatRules | None:
    try:
        return load_format_rule(school)
    except Exception:
        return None
