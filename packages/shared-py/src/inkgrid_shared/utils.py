"""基础工具函数"""
from inkgrid_shared.enums import FontSize

FONT_SIZE_TO_PT: dict[FontSize, float] = {
    FontSize.CHU_HAO: 42.0, FontSize.XIAO_CHU: 36.0,
    FontSize.YI_HAO: 26.0, FontSize.XIAO_YI: 24.0,
    FontSize.ER_HAO: 22.0, FontSize.XIAO_ER: 18.0,
    FontSize.SAN_HAO: 16.0, FontSize.XIAO_SAN: 15.0,
    FontSize.SI_HAO: 14.0, FontSize.XIAO_SI: 12.0,
    FontSize.WU_HAO: 10.5, FontSize.XIAO_WU: 9.0,
}

PT_TO_FONT_SIZE: dict[float, FontSize] = {v: k for k, v in FONT_SIZE_TO_PT.items()}

def font_size_to_pt(size: FontSize) -> float:
    return FONT_SIZE_TO_PT.get(size, 12.0)

def pt_to_font_size(pt: float) -> FontSize:
    closest = min(PT_TO_FONT_SIZE.keys(), key=lambda k: abs(k - pt))
    return PT_TO_FONT_SIZE[closest]

def parse_indent_to_chars(indent_cm: float) -> str:
    chars = round(indent_cm / 0.42)
    return f"{chars}字符"

def parse_line_spacing(multiplier: float) -> str:
    mapping = {1.0: "1倍", 1.25: "1.25倍", 1.5: "1.5倍", 2.0: "2倍"}
    return mapping.get(multiplier, f"{multiplier}倍")
