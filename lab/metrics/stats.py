"""Statistical utilities for performance data."""

import statistics
from typing import Any, Dict, List


def calculate_stats(values: List[float]) -> Dict[str, float]:
    """Calculate statistical measures for a list of values."""
    if not values:
        return {}

    sorted_values = sorted(values)
    n = len(sorted_values)

    stats = {
        "count": n,
        "sum": sum(values),
        "mean": statistics.mean(values),
        "median": statistics.median(values),
        "min": min(values),
        "max": max(values),
    }

    # Add standard deviation if we have more than one value
    if n > 1:
        stats["stdev"] = statistics.stdev(values)
        stats["variance"] = statistics.variance(values)

    # Add percentiles
    if n >= 4:
        stats["p50"] = sorted_values[int(n * 0.50)]
        stats["p75"] = sorted_values[int(n * 0.75)]
        stats["p90"] = sorted_values[int(n * 0.90)]
        stats["p95"] = sorted_values[int(n * 0.95)]
        stats["p99"] = sorted_values[int(n * 0.99)]

    return stats


def format_stats(stats: Dict[str, float], precision: int = 3) -> str:
    """Format statistics dictionary as a readable string."""
    if not stats:
        return "No statistics available"

    lines = []
    lines.append("Statistics:")
    lines.append(f"  Count: {stats.get('count', 0):.0f}")
    lines.append(f"  Mean: {stats.get('mean', 0):.{precision}f}")
    lines.append(f"  Median: {stats.get('median', 0):.{precision}f}")
    lines.append(f"  Min: {stats.get('min', 0):.{precision}f}")
    lines.append(f"  Max: {stats.get('max', 0):.{precision}f}")

    if "stdev" in stats:
        lines.append(f"  StdDev: {stats['stdev']:.{precision}f}")

    if "p95" in stats:
        lines.append(f"  P50: {stats['p50']:.{precision}f}")
        lines.append(f"  P95: {stats['p95']:.{precision}f}")
        lines.append(f"  P99: {stats['p99']:.{precision}f}")

    return "\n".join(lines)


def calculate_throughput(count: int, duration: float) -> float:
    """Calculate throughput (operations per second)."""
    if duration <= 0:
        return 0.0
    return count / duration


def format_throughput(count: int, duration: float) -> str:
    """Format throughput as a readable string."""
    ops_per_sec = calculate_throughput(count, duration)
    return f"{ops_per_sec:.2f} ops/sec ({count} operations in {duration:.3f}s)"
