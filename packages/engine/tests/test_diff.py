from inkgrid_shared.enums import SectionType as ST, FontSize as FS
from inkgrid_shared.models import PaperSection, FontSpec
from inkengine.diff import compute_diff

def test_compute_diff():
    before = [PaperSection(section_type=ST.BODY_TEXT, text="t", raw_xml="", page_number=1, paragraph_index=0, current_font=FontSpec(name="宋体", size=FS.XIAO_SI))]
    after = [PaperSection(section_type=ST.BODY_TEXT, text="t", raw_xml="", page_number=1, paragraph_index=0, current_font=FontSpec(name="黑体", size=FS.SAN_HAO))]
    result = compute_diff(before, after)
    assert result.total_changes > 0
