from inkgrid_shared.utils import pt_to_cm, cm_to_pt, inches_to_cm, parse_line_spacing

def test_pt_to_cm():
    assert abs(pt_to_cm(72) - 2.54) < 0.01

def test_cm_to_pt():
    assert abs(cm_to_pt(2.54) - 72) < 0.01

def test_inches_to_cm():
    assert abs(inches_to_cm(1.0) - 2.54) < 0.01

def test_parse_line_spacing():
    assert parse_line_spacing("1.5\u500d") == 1.5
    assert parse_line_spacing("\u5355\u500d") == 1.0
    assert parse_line_spacing("\u53cc\u500d") == 2.0
