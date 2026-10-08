def compact(value):
    if value is None: return "N/A"
    try:
        v = float(value)
    except (TypeError, ValueError):
        return str(value)
    if abs(v) >= 1_000_000: return f"{v/1_000_000:.1f}M"
    if abs(v) >= 1_000: return f"{v/1_000:.1f}K"
    return f"{v:.0f}"

def pct(value):
    return "N/A" if value is None else f"{value:.2f}%"
