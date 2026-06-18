def pt_to_cm(pt: float) -> float:
    return pt / 28.35


def cm_to_pt(cm: float) -> float:
    return cm * 28.35


def inches_to_cm(inches: float) -> float:
    return inches * 2.54


def parse_line_spacing(spacing: str) -> float:
    s = spacing.strip()
    if "单倍" in s or s == "1.0倍":
        return 1.0
    if "1.5倍" in s:
        return 1.5
    if "双倍" in s or s == "2.0倍":
        return 2.0
    try:
        num = "".join(c for c in s if c.isdigit() or c == ".")
        return float(num)
    except (ValueError, TypeError):
        return 1.5
