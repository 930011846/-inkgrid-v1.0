"""合规检查器"""
from inkgrid_shared.enums import SectionType, CheckStatus
from inkgrid_shared.models import Paper, FormatRules, CheckItem, CheckResult

# 基础必需章节（REFERENCE 和 REFERENCE_BODY 二选一即可）
REQUIRED_SECTIONS = [
    SectionType.PAPER_TITLE,
    SectionType.ABSTRACT_HEADING,
    SectionType.ABSTRACT_BODY,
    SectionType.KEYWORDS,
    SectionType.BODY_TEXT,
    SectionType.CHAPTER_HEADING,
]

# REFERENCE 等价类型：两者任一个存在即视为满足
REFERENCE_TYPES = {SectionType.REFERENCE, SectionType.REFERENCE_BODY}

SCHOOL_REQUIREMENTS: dict[str, list[SectionType]] = {
    "遵义医科大学": [
        SectionType.PAPER_TITLE,
        SectionType.ABSTRACT_HEADING,
        SectionType.ABSTRACT_BODY,
        SectionType.KEYWORDS,
        SectionType.ENGLISH_TITLE,
        SectionType.ENGLISH_ABSTRACT_HEADING,
        SectionType.ENGLISH_ABSTRACT_BODY,
        SectionType.ENGLISH_KEYWORDS,
        SectionType.HEADING_1,
        SectionType.BODY_TEXT,
        SectionType.REFERENCE_BODY,
        SectionType.THANKS_BODY,
    ],
}


def check_compliance(paper: Paper, rule: FormatRules | None = None) -> CheckResult:
    items: list[CheckItem] = []
    found = {s.section_type for s in paper.sections}

    # 根据学校选择检查标准
    req_sections = REQUIRED_SECTIONS
    if rule and rule.school in SCHOOL_REQUIREMENTS:
        req_sections = SCHOOL_REQUIREMENTS[rule.school]

    for req in req_sections:
        if req not in found:
            items.append(CheckItem(
                name=f"必需章节: {req.value}",
                status=CheckStatus.FAIL,
                message=f"缺失章节: {req.value}",
            ))

    # 参考文献数量检查（REFERENCE 和 REFERENCE_BODY 合计）
    ref_count = sum(1 for s in paper.sections
                    if s.section_type in REFERENCE_TYPES)
    if ref_count < 10:
        items.append(CheckItem(
            name="参考文献数量",
            status=CheckStatus.WARN,
            message=f"参考文献仅{ref_count}条，建议>=15条",
        ))

    return CheckResult(
        items=items,
        passed=sum(1 for i in items if i.status == CheckStatus.PASS),
        warned=sum(1 for i in items if i.status == CheckStatus.WARN),
        failed=sum(1 for i in items if i.status == CheckStatus.FAIL),
    )
