from docx import Document
from inkengine.parser import parse_docx

def test_parse_docx_basic(tmp_path):
    doc = Document()
    doc.add_paragraph("测试标题")
    doc.add_paragraph("正文段落。")
    fp = tmp_path / "test.docx"
    doc.save(str(fp))
    paper = parse_docx(fp)
    assert paper.filename == "test.docx"
    assert len(paper.sections) >= 1
