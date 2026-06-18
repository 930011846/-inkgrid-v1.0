"""共享领域模型"""
from pydantic import BaseModel, Field
from inkgrid_shared.enums import FontSize, Alignment, CheckStatus, TaskState, PaperSection

class FontSpec(BaseModel):
    name: str = Field(default="宋体")
    size: FontSize = Field(default=FontSize.XIAO_SI)
    bold: bool = False
    italic: bool = False

class ParagraphSpec(BaseModel):
    alignment: Alignment = Field(default=Alignment.JUSTIFY)
    first_line_indent: str = Field(default="2字符")
    line_spacing: str = Field(default="1.5倍")
    space_before: str = Field(default="0行")
    space_after: str = Field(default="0行")

class SectionRule(BaseModel):
    section: PaperSection
    description: str = ""
    chinese_font: FontSpec = Field(default_factory=FontSpec)
    western_font: FontSpec = Field(default_factory=FontSpec)
    paragraph: ParagraphSpec = Field(default_factory=ParagraphSpec)

class FormatRule(BaseModel):
    school: str
    source: str = ""
    sections: dict[PaperSection, SectionRule] = Field(default_factory=dict)

class SectionInfo(BaseModel):
    section: PaperSection
    text_preview: str = ""
    current_font: FontSpec | None = None
    current_paragraph: ParagraphSpec | None = None

class Paper(BaseModel):
    filename: str = ""
    sections: list[SectionInfo] = Field(default_factory=list)
    page_count: int = 0
    word_count: int = 0

class DiffEntry(BaseModel):
    section: PaperSection
    field: str
    before: str
    after: str

class DiffResult(BaseModel):
    entries: list[DiffEntry] = Field(default_factory=list)

class CheckItem(BaseModel):
    section: PaperSection
    rule: str
    status: CheckStatus = CheckStatus.PASS
    message: str = ""

class CheckResult(BaseModel):
    items: list[CheckItem] = Field(default_factory=list)
    pass_count: int = 0
    warn_count: int = 0
    fail_count: int = 0

class FormatTask(BaseModel):
    task_id: str
    state: TaskState = TaskState.PENDING
    progress: int = Field(default=0, ge=0, le=100)
    diff: DiffResult = Field(default_factory=DiffResult)
    check: CheckResult = Field(default_factory=CheckResult)
    error: str = ""
