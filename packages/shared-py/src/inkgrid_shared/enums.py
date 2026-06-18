"""共享枚举定义"""
from enum import StrEnum

class FontSize(StrEnum):
    CHU_HAO = "初号"
    XIAO_CHU = "小初"
    YI_HAO = "一号"
    XIAO_YI = "小一"
    ER_HAO = "二号"
    XIAO_ER = "小二"
    SAN_HAO = "三号"
    XIAO_SAN = "小三"
    SI_HAO = "四号"
    XIAO_SI = "小四"
    WU_HAO = "五号"
    XIAO_WU = "小五"

class Alignment(StrEnum):
    LEFT = "左对齐"
    CENTER = "居中"
    RIGHT = "右对齐"
    JUSTIFY = "两端对齐"

class CheckStatus(StrEnum):
    PASS = "pass"
    WARN = "warn"
    FAIL = "fail"

class TaskState(StrEnum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

class PaperSection(StrEnum):
    PAPER_TITLE = "paper_title"
    AUTHOR_INFO = "author_info"
    ABSTRACT_HEADING = "abstract_heading"
    ABSTRACT_BODY = "abstract_body"
    KEYWORDS = "keywords"
    BODY_TEXT = "body_text"
    HEADING_1 = "heading_1"
    HEADING_2 = "heading_2"
    HEADING_3 = "heading_3"
    CAPTION = "caption"
    TABLE_CONTENT = "table_content"
    REFERENCE = "reference"
