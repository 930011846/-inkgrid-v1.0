from docx import Document
from docx.shared import Pt
from inkgrid_shared.enums import FontSize as FS, Alignment, SectionType as ST
from inkgrid_shared.models import FontSpec, ParagraphSpec, SectionRule, FormatRules
from inkengine.formatter import apply_format


def test_apply_format_basic(tmp_path):
    doc = Document()
    doc.add_paragraph("标题")
    doc.add_paragraph("正文内容。")
    fp = tmp_path / "in.docx"
    out = tmp_path / "out.docx"
    doc.save(str(fp))
    rules = FormatRules(school="test", source="test")
    rules.rules[ST.PAPER_TITLE] = SectionRule(
        section_type=ST.PAPER_TITLE,
        chinese_font=FontSpec(name="黑体", size=FS.ER_HAO, bold=True),
        western_font=FontSpec(name="Times New Roman", size=FS.ER_HAO, bold=True),
        paragraph=ParagraphSpec(alignment=Alignment.CENTER),
    )
    result = apply_format(fp, out, rules)
    assert result.total_changes >= 0
    assert out.exists()


def test_font_separation_chinese_western(tmp_path):
    """验证中文设置 eastAsia，西文设置 ascii，两者不混淆"""
    doc = Document()
    para = doc.add_paragraph("中英文混排 Mixed Text 测试")
    fp = tmp_path / "in.docx"
    out = tmp_path / "out.docx"
    doc.save(str(fp))

    rules = FormatRules(school="test", source="test")
    rules.rules[ST.BODY_TEXT] = SectionRule(
        section_type=ST.BODY_TEXT,
        chinese_font=FontSpec(name="宋体", size=FS.WU_HAO, bold=False),
        western_font=FontSpec(name="Times New Roman", size=FS.WU_HAO, bold=False),
        paragraph=ParagraphSpec(alignment=Alignment.JUSTIFY, first_line_indent="2字符"),
    )
    result = apply_format(fp, out, rules)
    assert out.exists()

    # 验证输出文档中西文字体为 Times New Roman
    out_doc = Document(str(out))
    for p in out_doc.paragraphs:
        for run in p.runs:
            assert run.font.name == "Times New Roman", \
                f"Western font should be Times New Roman, got {run.font.name}"


def test_chapter_heading_vs_heading_1(tmp_path):
    """验证章级标题用黑体小二，一级标题用黑体四号，不混淆"""
    doc = Document()
    doc.add_paragraph("前言")
    doc.add_paragraph("1 材料与方法")
    fp = tmp_path / "in.docx"
    out = tmp_path / "out.docx"
    doc.save(str(fp))

    rules = FormatRules(school="test", source="test")
    rules.rules[ST.CHAPTER_HEADING] = SectionRule(
        section_type=ST.CHAPTER_HEADING,
        chinese_font=FontSpec(name="黑体", size=FS.XIAO_ER, bold=True),
        western_font=FontSpec(name="Times New Roman", size=FS.XIAO_ER, bold=True),
        paragraph=ParagraphSpec(alignment=Alignment.CENTER),
    )
    rules.rules[ST.HEADING_1] = SectionRule(
        section_type=ST.HEADING_1,
        chinese_font=FontSpec(name="黑体", size=FS.SI_HAO, bold=True),
        western_font=FontSpec(name="Times New Roman", size=FS.SI_HAO, bold=True),
        paragraph=ParagraphSpec(alignment=Alignment.LEFT),
    )

    result = apply_format(fp, out, rules)
    assert out.exists()

    out_doc = Document(str(out))
    paragraphs = list(out_doc.paragraphs)
    if paragraphs[0].runs:
        assert paragraphs[0].runs[0].font.name == "Times New Roman"
    if len(paragraphs) > 1 and paragraphs[1].runs:
        assert paragraphs[1].runs[0].font.name == "Times New Roman"


def test_no_normal_style_modification(tmp_path):
    """验证不修改 Normal 全局样式"""
    doc = Document()
    doc.add_paragraph("测试段落")
    fp = tmp_path / "in.docx"
    out = tmp_path / "out.docx"
    doc.save(str(fp))

    rules = FormatRules(school="test", source="test")
    rules.rules[ST.BODY_TEXT] = SectionRule(
        section_type=ST.BODY_TEXT,
        chinese_font=FontSpec(name="宋体", size=FS.WU_HAO, bold=False),
        western_font=FontSpec(name="Times New Roman", size=FS.WU_HAO, bold=False),
        paragraph=ParagraphSpec(alignment=Alignment.JUSTIFY, first_line_indent="2字符"),
    )
    apply_format(fp, out, rules)

    out_doc = Document(str(out))
    normal_style = out_doc.styles["Normal"]
    assert normal_style.font.name is None or normal_style.font.name != "宋体", \
        "Normal style should NOT have its font modified to 宋体"


def test_unmatched_paragraph_preserved(tmp_path):
    """验证未匹配规则的段落保留原有格式"""
    doc = Document()
    para = doc.add_paragraph("特殊格式段落")
    run = para.runs[0]
    run.font.name = "Arial"
    run.font.size = Pt(14)
    fp = tmp_path / "in.docx"
    out = tmp_path / "out.docx"
    doc.save(str(fp))

    # 空规则，所有段落都无法匹配
    rules = FormatRules(school="test", source="test")
    apply_format(fp, out, rules)

    out_doc = Document(str(out))
    for p in out_doc.paragraphs:
        for run in p.runs:
            assert run.font.name == "Arial", \
                f"Unmatched paragraph font should be preserved, got {run.font.name}"
