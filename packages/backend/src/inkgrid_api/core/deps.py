from pathlib import Path
from inkgrid_shared.models import FormatRules
from inkengine.rules_loader import get_rules_for_school, list_available_rules
from .config import settings


def get_rules_dir() -> Path:
    return settings.rules_dir


def get_available_standards() -> list[FormatRules]:
    return list_available_rules(settings.rules_dir)


def resolve_rules(school: str) -> FormatRules | None:
    return get_rules_for_school(school, settings.rules_dir)
