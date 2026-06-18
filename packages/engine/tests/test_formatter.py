from docx import Document
from inkgrid_shared.enums import FontSize as FS, Alignment, SectionType as ST
from inkgrid_shared.models import FontSpec, ParagraphSpec, SectionRule, FormatRules
from inkengine.formatter import apply_format


def test_apply_format(tmp_path):
    doc = Document()
    doc.add_paragraph('标题')
    doc.add_paragraph('正文内容。')
    fp = tmp_path / 'in.docx'
    out = tmp_path / 'out.docx'
    doc.save(str(fp))
    rules = FormatRules(school='test', source='test')
    rules.rules[ST.PAPER_TITLE] = SectionRule(
        section_type=ST.PAPER_TITLE,
        chinese_font=FontSpec(name='黑体', size=FS.ER_HAO, bold=True),
        western_font=FontSpec(name='Times New Roman', size=FS.ER_HAO, bold=True),
        paragraph=ParagraphSpec(alignment=Alignment.CENTER),
    )
    result = apply_format(fp, out, rules)
    assert result.total_changes >= 0
    assert out.exists()
