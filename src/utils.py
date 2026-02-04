"""Utility functions"""


def format_value(value):
    """Format currency values for display"""
    if value >= 1_000_000:
        return f"€{value/1_000_000:.1f}M"
    elif value >= 1_000:
        return f"€{value/1_000:.0f}K"
    return f"€{value:.0f}"


def clean_stat_value(value):
    """Clean stat value that might contain +/- modifiers"""
    try:
        return float(str(value).split('+')[0].split('-')[0])
    except:
        return 0
