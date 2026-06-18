from enum import Enum


class FontSize(str, Enum):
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

    @classmethod
    def from_pt(cls, pt: float) -> "FontSize":
        mapping = {
            42: cls.CHU_HAO, 36: cls.XIAO_CHU, 26: cls.YI_HAO,
            24: cls.XIAO_YI, 22: cls.ER_HAO, 18: cls.XIAO_ER,
            16: cls.SAN_HAO, 15: cls.XIAO_SAN, 14: cls.SI_HAO,
            12: cls.XIAO_SI, 10.5: cls.WU_HAO, 9: cls.XIAO_WU,
        }
        closest = min(mapping.keys(), key=lambda k: abs(k - pt))
        return mapping[closest]

    @classmethod
    def to_pt(cls, size: "FontSize") -> float:
        mapping = {
            cls.CHU_HAO: 42, cls.XIAO_CHU: 36, cls.YI_HAO: 26,
            cls.XIAO_YI: 24, cls.ER_HAO: 22, cls.XIAO_ER: 18,
            cls.SAN_HAO: 16, cls.XIAO_SAN: 15, cls.SI_HAO: 14,
            cls.XIAO_SI: 12, cls.WU_HAO: 10.5, cls.XIAO_WU: 9,
        }
        return mapping[size]


class Alignment(str, Enum):
    LEFT = "左对齐"
    CENTER = "居中"
    RIGHT = "右对齐"
    JUSTIFY = "两端对齐"
    DISTRIBUTED = "分散对齐"

    @classmethod
    def to_wd_align(cls, align: "Alignment") -> int:
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        mapping = {
            cls.LEFT: WD_ALIGN_PARAGRAPH.LEFT,
            cls.CENTER: WD_ALIGN_PARAGRAPH.CENTER,
            cls.RIGHT: WD_ALIGN_PARAGRAPH.RIGHT,
            cls.JUSTIFY: WD_ALIGN_PARAGRAPH.JUSTIFY,
            cls.DISTRIBUTED: WD_ALIGN_PARAGRAPH.DISTRIBUTE,
        }
        return mapping[align]


class SectionType(str, Enum):
    # 封面
    COVER_TITLE = "cover_title"
    COVER_INFO = "cover_info"
    COVER_DEPT = "cover_dept"
    # 目录
    TOC_BODY = "toc_body"
    # 中文摘要
    PAPER_TITLE = "paper_title"
    AUTHOR_INFO = "author_info"
    ABSTRACT_HEADING = "abstract_heading"
    ABSTRACT_BODY = "abstract_body"
    KEYWORDS = "keywords"
    # 英文摘要
    ENGLISH_TITLE = "english_title"
    ENGLISH_ABSTRACT_HEADING = "english_abstract_heading"
    ENGLISH_ABSTRACT_BODY = "english_abstract_body"
    ENGLISH_KEYWORDS = "english_keywords"
    # 章级标题（前言/结论/参考文献/致谢 作为章节标题）
    CHAPTER_HEADING = "chapter_heading"
    # 正文层级标题
    HEADING_1 = "heading_1"
    HEADING_2 = "heading_2"
    HEADING_3 = "heading_3"
    # 正文
    BODY_TEXT = "body_text"
    CAPTION = "caption"
    TABLE_CONTENT = "table_content"
    # 参考文献
    REFERENCE = "reference"
    REFERENCE_BODY = "reference_body"
    # 致谢
    THANKS_HEADING = "thanks_heading"
    THANKS_BODY = "thanks_body"
    # 其他
    UNKNOWN = "unknown"


class CheckStatus(str, Enum):
    PASS = "pass"
    WARN = "warn"
    FAIL = "fail"


class TaskStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class SchoolKey(str, Enum):
    DEFAULT = "default"
    ZUNYI = "zunyi"
