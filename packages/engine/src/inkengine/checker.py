from inkgrid_shared.enums import CheckStatus, SectionType
from inkgrid_shared.models import Paper, CheckItem, CheckResult

def check_compliance(paper: Paper) -> CheckResult:
    items: list[CheckItem] = []
    has_title = any(s.section_type == SectionType.PAPER_TITLE for s in paper.sections)
    items.append(CheckItem(name="论文标题", status=CheckStatus.PASS if has_title else CheckStatus.FAIL, message="标题已检测" if has_title else "缺少论文标题"))
    has_abstract = any(s.section_type == SectionType.ABSTRACT_HEADING for s in paper.sections)
    items.append(CheckItem(name="摘要", status=CheckStatus.PASS if has_abstract else CheckStatus.WARN, message="摘要已检测" if has_abstract else "建议添加摘要"))
    has_keywords = any(s.section_type == SectionType.KEYWORDS for s in paper.sections)
    items.append(CheckItem(name="关键词", status=CheckStatus.PASS if has_keywords else CheckStatus.WARN, message="关键词已检测" if has_keywords else "建议添加关键词"))
    body_count = sum(1 for s in paper.sections if s.section_type == SectionType.BODY_TEXT)
    items.append(CheckItem(name="正文内容", status=CheckStatus.PASS if body_count >= 5 else CheckStatus.WARN, message=f"正文 {body_count} 段" if body_count >= 5 else f"正文仅有 {body_count} 段，建议充实内容"))
    heading_count = sum(1 for s in paper.sections if s.section_type in (SectionType.HEADING_1, SectionType.HEADING_2, SectionType.HEADING_3))
    items.append(CheckItem(name="章节结构", status=CheckStatus.PASS if heading_count >= 1 else CheckStatus.WARN, message=f"检测到 {heading_count} 个章节标题" if heading_count >= 1 else "未检测到章节标题"))
    return CheckResult(items=items, passed=sum(1 for i in items if i.status == CheckStatus.PASS), warned=sum(1 for i in items if i.status == CheckStatus.WARN), failed=sum(1 for i in items if i.status == CheckStatus.FAIL))
