from pathlib import Path
from inkgrid_shared.models import FormatRules
from inkengine.parser import parse_docx
from inkengine.formatter import apply_format
from inkengine.diff import compute_diff
from inkengine.checker import check_compliance


def run_format(input_path: Path, rules: FormatRules, output_path: Path) -> dict:
    before = parse_docx(input_path)
    apply_format(input_path, rules, output_path)
    after = parse_docx(output_path)
    diff = compute_diff(before.sections, after.sections)
    check = check_compliance(after)
    return {
        "diff": diff.model_dump(),
        "check": check.model_dump(),
        "output_path": str(output_path),
    }
