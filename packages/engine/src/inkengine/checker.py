"""合规检查器"""
from inkgrid_shared.enums import SectionType, CheckStatus
from inkgrid_shared.models import Paper, FormatRules, CheckItem, CheckResult

REQUIRED_SECTIONS = [
    SectionType.PAPER_TITLE, SectionType.ABSTRACT_HEADING,
    SectionType.ABSTRACT_BODY, SectionType.KEYWORDS,
    SectionType.BODY_TEXT, SectionType.REFERENCE,
]


def check_compliance(paper: Paper, rule: FormatRules | None = None) -> CheckResult:
    items: list[CheckItem] = []
    found = {s.section_type for s in paper.sections}
    for req in REQUIRED_SECTIONS:
        if req not in found:
            items.append(CheckItem(
                name=f'必需章节: {req.value}',
                status=CheckStatus.FAIL,
                message=f'缺失章节: {req.value}',
            ))
    ref_count = sum(1 for s in paper.sections if s.section_type == SectionType.REFERENCE)
    if ref_count < 10:
        items.append(CheckItem(
            name='参考文献数量',
            status=CheckStatus.WARN,
            message=f'参考文献仅{ref_count}条，建议>=15条',
        ))
    return CheckResult(
        items=items,
        passed=sum(1 for i in items if i.status == CheckStatus.PASS),
        warned=sum(1 for i in items if i.status == CheckStatus.WARN),
        failed=sum(1 for i in items if i.status == CheckStatus.FAIL),
    )
