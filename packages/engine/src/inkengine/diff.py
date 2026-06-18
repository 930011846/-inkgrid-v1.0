from inkgrid_shared.models import PaperSection, DiffItem, DiffResult

def compute_diff(before: list[PaperSection], after: list[PaperSection]) -> DiffResult:
    items: list[DiffItem] = []
    for b_sec, a_sec in zip(before, after):
        if b_sec.section_type != a_sec.section_type: continue
        st = b_sec.section_type
        if b_sec.current_font and a_sec.current_font:
            bf, af = b_sec.current_font, a_sec.current_font
            if bf.name != af.name: items.append(DiffItem(section_type=st, field="font.name", before=bf.name, after=af.name))
            if bf.size != af.size: items.append(DiffItem(section_type=st, field="font.size", before=bf.size.value, after=af.size.value))
            if bf.bold != af.bold: items.append(DiffItem(section_type=st, field="font.bold", before=str(bf.bold), after=str(af.bold)))
        if b_sec.current_paragraph and a_sec.current_paragraph:
            bp, ap = b_sec.current_paragraph, a_sec.current_paragraph
            if bp.alignment != ap.alignment: items.append(DiffItem(section_type=st, field="paragraph.alignment", before=bp.alignment.value, after=ap.alignment.value))
            if bp.first_line_indent != ap.first_line_indent: items.append(DiffItem(section_type=st, field="paragraph.first_line_indent", before=bp.first_line_indent, after=ap.first_line_indent))
    return DiffResult(items=items, total_changes=len(items))
