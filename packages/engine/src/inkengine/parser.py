"""文档解析器 — 上下文感知的段落类型识别

三遍分类：
1. 单段推断（关键词 / 模式 / 标题行 / 作者行）
2. 上下文修正（英文区 / 参考文献区 / 致谢区）
3. 无编号标题识别 — 短文本无标点段落按长度分配层级

层级分配规则（无编号文档）：
- chapter_heading: 章级关键词精确匹配
- heading_1: 编号匹配 or 无编号较长标题 (>=5字)
- heading_2: 无编号较短标题 (<5字)
- heading_3: 仅编号文档 (1.1.1) 或更深子节
"""
import re
from pathlib import Path
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from inkgrid_shared.enums import SectionType, Alignment, FontSize
from inkgrid_shared.models import FontSpec, ParagraphSpec, PaperSection, Paper

ALIGNMENT_MAP = {
    WD_ALIGN_PARAGRAPH.LEFT: Alignment.LEFT,
    WD_ALIGN_PARAGRAPH.CENTER: Alignment.CENTER,
    WD_ALIGN_PARAGRAPH.RIGHT: Alignment.RIGHT,
    WD_ALIGN_PARAGRAPH.JUSTIFY: Alignment.JUSTIFY,
    WD_ALIGN_PARAGRAPH.DISTRIBUTE: Alignment.DISTRIBUTED,
}

CHAPTER_HEADING_KEYWORDS = [
    "引言", "前言", "绪论", "导论", "概论",
    "结论", "总结", "结语", "展望", "讨论",
    "参考文献", "致谢", "附录",
    "综述", "概述", "背景",
]

ENGLISH_THRESHOLD = 0.6
HEADING_3_PATTERN = re.compile(r'^\s*\d+\.\d+\.\d+[.\s、]?\s*\S')
HEADING_2_PATTERN = re.compile(r'^\s*\d+\.\d+[.\s、]?\s*\S')
HEADING_1_PATTERN = re.compile(r'^\s*(?:\d+[.\s、]|[一二三四五六七八九十]+[、．.])[ \t]*\S')
CAPTION_PATTERN = re.compile(r'^\s*(?:图|表|Fig|Table)\s*\d+', re.IGNORECASE)
REF_ENTRY_PATTERN = re.compile(r'^\s*\[\d+\]')
SENTENCE_END_PUNCTUATION = set("。，、；：？！）)」』】》…,.;:?!)]}")
MAX_HEADING_LENGTH = 15
TITLE_KEYWORDS = ["研究", "分析", "探讨", "评价", "测定", "检测", "建立", "验证", "调查"]
TITLE_DETECTION_WINDOW = 6

# 无编号标题: >=5字 → heading_1, <5字 → heading_2
UNNUMBERED_HEADING_1_MIN_LEN = 5


def _is_mostly_english(text: str) -> bool:
    if not text:
        return False
    ascii_count = sum(1 for c in text if ord(c) < 128 and not c.isspace())
    total = sum(1 for c in text if not c.isspace())
    return total > 0 and (ascii_count / total) >= ENGLISH_THRESHOLD


def _looks_like_heading(text: str) -> bool:
    t = text.strip()
    if not t or len(t) > MAX_HEADING_LENGTH:
        return False
    if t[-1] in SENTENCE_END_PUNCTUATION:
        return False
    if CAPTION_PATTERN.match(t):
        return False
    if REF_ENTRY_PATTERN.match(t):
        return False
    if not re.search(r'[\u4e00-\u9fff]', t):
        return False
    return True


def _looks_like_paper_title(text: str) -> bool:
    t = text.strip()
    if not t or len(t) < 5 or len(t) > 40:
        return False
    if t[-1] in SENTENCE_END_PUNCTUATION:
        return False
    return any(kw in t for kw in TITLE_KEYWORDS)


def _looks_like_author_line(text: str) -> bool:
    t = text.strip()
    if not t or len(t) > 30:
        return False
    if ("，" in t or "、" in t or "；" in t) and re.search(r'[\u4e00-\u9fff]{2,3}', t):
        return True
    return False


def _classify_paragraph(text: str) -> SectionType:
    return _guess_section(text)


def _guess_section(text: str, prev: SectionType | None = None, para_index: int = 999) -> SectionType:
    t = text.strip()
    if not t:
        return SectionType.UNKNOWN

    if "学校代码" in t or "学号" in t or "密级" in t:
        return SectionType.COVER_INFO
    if ("毕业论文" in t or "学位论文" in t) and len(t) < 30:
        return SectionType.COVER_TITLE
    if "教务处" in t or ("年" in t and "月" in t and "日" in t and len(t) < 20):
        return SectionType.COVER_DEPT

    for kw in CHAPTER_HEADING_KEYWORDS:
        if t == kw:
            return SectionType.CHAPTER_HEADING

    if t == "摘要" or (t.startswith("摘") and "要" in t and len(t) <= 4):
        return SectionType.ABSTRACT_HEADING
    if t.startswith("关键词") or t.startswith("关键词：") or t.startswith("关键词:"):
        return SectionType.KEYWORDS

    if t.lower().strip() == "abstract":
        return SectionType.ENGLISH_ABSTRACT_HEADING
    if t.lower().startswith("keywords") or t.lower().startswith("key words"):
        return SectionType.ENGLISH_KEYWORDS

    if CAPTION_PATTERN.match(t):
        return SectionType.CAPTION
    if REF_ENTRY_PATTERN.match(t):
        return SectionType.REFERENCE_BODY

    if HEADING_3_PATTERN.match(t):
        return SectionType.HEADING_3
    if HEADING_2_PATTERN.match(t):
        return SectionType.HEADING_2
    if HEADING_1_PATTERN.match(t):
        return SectionType.HEADING_1

    is_eng = _is_mostly_english(t)
    if is_eng and prev is not None:
        if prev in (SectionType.ENGLISH_ABSTRACT_HEADING, SectionType.ENGLISH_ABSTRACT_BODY):
            return SectionType.ENGLISH_ABSTRACT_BODY
        if prev == SectionType.ENGLISH_KEYWORDS:
            return SectionType.ENGLISH_KEYWORDS

    if para_index <= TITLE_DETECTION_WINDOW and _looks_like_paper_title(t):
        return SectionType.PAPER_TITLE
    if para_index <= TITLE_DETECTION_WINDOW and _looks_like_author_line(t):
        return SectionType.AUTHOR_INFO

    return SectionType.BODY_TEXT


def _classify_document(paragraphs: list) -> list[tuple[str, SectionType]]:
    results: list[tuple[str, SectionType]] = []
    prev_type = SectionType.UNKNOWN

    # === 第一遍：单段分类 ===
    for idx, p in enumerate(paragraphs):
        text = p.text.strip()
        if not text:
            results.append((text, SectionType.UNKNOWN))
            continue
        st = _guess_section(text, prev_type, para_index=idx)
        results.append((text, st))
        if st != SectionType.UNKNOWN:
            prev_type = st

    # === 第二遍：上下文修正 ===
    in_english_section = False
    in_reference_section = False
    in_thanks_section = False

    for i, (text, st) in enumerate(results):
        if st == SectionType.UNKNOWN:
            continue
        if st == SectionType.ABSTRACT_HEADING:
            in_english_section = False
        elif st == SectionType.ENGLISH_ABSTRACT_HEADING:
            in_english_section = True
        elif st == SectionType.CHAPTER_HEADING:
            in_english_section = False
            if text == "参考文献":
                in_reference_section = True
                in_thanks_section = False
            elif text == "致谢":
                in_reference_section = False
                in_thanks_section = True
            else:
                in_reference_section = False
                in_thanks_section = False

        if in_english_section and st == SectionType.BODY_TEXT and _is_mostly_english(text):
            results[i] = (text, SectionType.ENGLISH_ABSTRACT_BODY)
        if in_reference_section and st not in (SectionType.CHAPTER_HEADING,):
            results[i] = (text, SectionType.REFERENCE_BODY)
        if in_thanks_section and st not in (SectionType.CHAPTER_HEADING,):
            results[i] = (text, SectionType.THANKS_BODY)

    # === 第三遍：无编号标题识别 ===
    # 短文本无标点 → heading_1 (>=5字) or heading_2 (<5字)
    for i, (text, st) in enumerate(results):
        if st != SectionType.BODY_TEXT:
            continue
        if not _looks_like_heading(text):
            continue
        if len(text) >= UNNUMBERED_HEADING_1_MIN_LEN:
            results[i] = (text, SectionType.HEADING_1)
        else:
            results[i] = (text, SectionType.HEADING_2)

    return results


def parse_docx(path: str | Path) -> Paper:
    doc = Document(str(path))
    filename = Path(path).name
    paragraphs = list(doc.paragraphs)
    classified = _classify_document(paragraphs)

    sections: list[PaperSection] = []
    for para_index, (para, (text, section_type)) in enumerate(zip(paragraphs, classified)):
        if not text or section_type == SectionType.UNKNOWN:
            continue

        font = FontSpec(name="宋体", size=FontSize.XIAO_SI)
        align = Alignment.JUSTIFY
        if para.paragraph_format.alignment is not None:
            align = ALIGNMENT_MAP.get(para.paragraph_format.alignment, Alignment.JUSTIFY)
        if para.runs:
            run = para.runs[0]
            font_name = run.font.name or "宋体"
            font_size = run.font.size
            if font_size:
                try:
                    size_pt = font_size / 12700
                    size = FontSize.from_pt(size_pt)
                except Exception:
                    size = FontSize.XIAO_SI
            else:
                size = FontSize.XIAO_SI
            font = FontSpec(name=font_name, size=size, bold=bool(run.font.bold))

        sections.append(PaperSection(
            section_type=section_type,
            text=text,
            raw_xml=para._element.xml,
            page_number=0,
            paragraph_index=para_index,
            current_font=font,
            current_paragraph=ParagraphSpec(alignment=align),
        ))

    return Paper(
        filename=filename,
        page_count=max(1, len(sections) // 30 + 1),
        word_count=sum(len(s.text) for s in sections),
        sections=sections,
    )
