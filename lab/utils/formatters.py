"""Formatting utilities for output."""

from typing import Union


def format_duration(seconds: float, precision: int = 3) -> str:
    """Format duration in human-readable format."""
    if seconds < 0.001:
        return f"{seconds * 1_000_000:.{precision}f}µs"
    elif seconds < 1:
        return f"{seconds * 1000:.{precision}f}ms"
    elif seconds < 60:
        return f"{seconds:.{precision}f}s"
    elif seconds < 3600:
        minutes = int(seconds // 60)
        secs = seconds % 60
        return f"{minutes}m {secs:.{precision}f}s"
    else:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = seconds % 60
        return f"{hours}h {minutes}m {secs:.{precision}f}s"


def format_memory(bytes_size: int) -> str:
    """Format memory size in human-readable format."""
    if bytes_size < 1024:
        return f"{bytes_size} B"
    elif bytes_size < 1024**2:
        return f"{bytes_size / 1024:.2f} KB"
    elif bytes_size < 1024**3:
        return f"{bytes_size / (1024 ** 2):.2f} MB"
    else:
        return f"{bytes_size / (1024 ** 3):.2f} GB"


def format_number(num: Union[int, float], precision: int = 2) -> str:
    """Format large numbers with thousands separators."""
    if isinstance(num, float):
        return f"{num:,.{precision}f}"
    return f"{num:,}"


def format_percentage(value: float, total: float, precision: int = 1) -> str:
    """Format as percentage."""
    if total == 0:
        return "0%"
    percentage = (value / total) * 100
    return f"{percentage:.{precision}f}%"


def format_rate(count: int, duration: float) -> str:
    """Format rate (items per second)."""
    if duration <= 0:
        return "N/A"
    rate = count / duration
    return f"{format_number(rate)} ops/s"


def print_header(title: str, width: int = 60, char: str = "=") -> None:
    """Print a formatted header."""
    print(f"\n{char * width}")
    print(f"{title:^{width}}")
    print(f"{char * width}")


def print_separator(width: int = 60, char: str = "-") -> None:
    """Print a separator line."""
    print(char * width)


def format_table_row(columns: list, widths: list) -> str:
    """Format a table row with specified column widths."""
    parts = []
    for col, width in zip(columns, widths):
        parts.append(str(col).ljust(width))
    return " | ".join(parts)
