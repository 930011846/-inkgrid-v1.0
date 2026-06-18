from typing import Optional
from pydantic import BaseModel, Field
from .enums import FontSize, Alignment, SectionType, CheckStatus


class FontSpec(BaseModel):
    name: str
    size: FontSize
    bold: bool = False
    italic: bool = False


class ParagraphSpec(BaseModel):
    alignment: Alignment = Alignment.JUSTIFY
    first_line_indent: str = "0字符"
    line_spacing: str = "1.5倍"
    space_before: str = "0行"
    space_after: str = "0行"


class SectionRule(BaseModel):
    section_type: SectionType
    chinese_font: FontSpec
    western_font: FontSpec
    paragraph: ParagraphSpec
    description: str = ""


class FormatRules(BaseModel):
    school: str
    source: str
    rules: dict[SectionType, SectionRule] = Field(default_factory=dict)


class PaperSection(BaseModel):
    section_type: SectionType
    text: str
    raw_xml: str
    page_number: int
    paragraph_index: int
    current_font: Optional[FontSpec] = None
    current_paragraph: Optional[ParagraphSpec] = None


class Paper(BaseModel):
    filename: str
    page_count: int = 0
    word_count: int = 0
    sections: list[PaperSection] = Field(default_factory=list)
    detected_school: Optional[str] = None


class DiffItem(BaseModel):
    section_type: SectionType
    field: str
    before: str
    after: str


class DiffResult(BaseModel):
    items: list[DiffItem] = Field(default_factory=list)
    total_changes: int = 0
    post_processing_hints: list[str] = Field(default_factory=list)


class CheckItem(BaseModel):
    name: str
    status: CheckStatus
    message: str


class CheckResult(BaseModel):
    items: list[CheckItem] = Field(default_factory=list)
    passed: int = 0
    warned: int = 0
    failed: int = 0
