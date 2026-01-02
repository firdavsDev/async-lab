"""Performance monitoring and metrics collection."""

import asyncio
import time
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class PerformanceMetrics:
    """Container for performance metrics."""

    operation: str
    duration: float
    start_time: float
    end_time: float
    success: bool = True
    error: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


class MetricsCollector:
    """Collects and aggregates performance metrics."""

    def __init__(self):
        self.metrics: List[PerformanceMetrics] = []
        self.operation_counts: Dict[str, int] = defaultdict(int)
        self.operation_times: Dict[str, List[float]] = defaultdict(list)

    def record(self, metric: PerformanceMetrics) -> None:
        """Record a performance metric."""
        self.metrics.append(metric)
        self.operation_counts[metric.operation] += 1
        self.operation_times[metric.operation].append(metric.duration)

    def get_summary(self, operation: Optional[str] = None) -> Dict[str, Any]:
        """Get summary statistics for metrics."""
        if operation:
            metrics = [m for m in self.metrics if m.operation == operation]
        else:
            metrics = self.metrics

        if not metrics:
            return {}

        durations = [m.duration for m in metrics]
        successes = sum(1 for m in metrics if m.success)
        failures = len(metrics) - successes

        return {
            "total_operations": len(metrics),
            "successful": successes,
            "failed": failures,
            "total_duration": sum(durations),
            "avg_duration": sum(durations) / len(durations),
            "min_duration": min(durations),
            "max_duration": max(durations),
        }

    def print_summary(self, operation: Optional[str] = None) -> None:
        """Print a formatted summary."""
        summary = self.get_summary(operation)

        if not summary:
            print("No metrics recorded")
            return

        title = (
            f"Metrics Summary - {operation}" if operation else "Overall Metrics Summary"
        )
        print(f"\n{'='*50}")
        print(title)
        print(f"{'='*50}")
        print(f"Total Operations: {summary['total_operations']}")
        print(f"Successful: {summary['successful']}")
        print(f"Failed: {summary['failed']}")
        print(f"Total Duration: {summary['total_duration']:.3f}s")
        print(f"Average Duration: {summary['avg_duration']:.3f}s")
        print(f"Min Duration: {summary['min_duration']:.3f}s")
        print(f"Max Duration: {summary['max_duration']:.3f}s")
        print(f"{'='*50}\n")

    def clear(self) -> None:
        """Clear all collected metrics."""
        self.metrics.clear()
        self.operation_counts.clear()
        self.operation_times.clear()


class PerformanceMonitor:
    """Monitor async operation performance."""

    def __init__(self, operation: str, collector: Optional[MetricsCollector] = None):
        self.operation = operation
        self.collector = collector
        self.start_time: Optional[float] = None
        self.end_time: Optional[float] = None
        self.success = True
        self.error: Optional[str] = None
        self.metadata: Dict[str, Any] = {}

    async def __aenter__(self):
        """Start monitoring."""
        self.start_time = time.perf_counter()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Stop monitoring and record metrics."""
        self.end_time = time.perf_counter()

        if exc_type:
            self.success = False
            self.error = str(exc_val)

        metric = PerformanceMetrics(
            operation=self.operation,
            duration=self.end_time - self.start_time,
            start_time=self.start_time,
            end_time=self.end_time,
            success=self.success,
            error=self.error,
            metadata=self.metadata,
        )

        if self.collector:
            self.collector.record(metric)

        return False  # Don't suppress exceptions

    def add_metadata(self, key: str, value: Any) -> None:
        """Add metadata to the metric."""
        self.metadata[key] = value


class TaskMonitor:
    """Monitor asyncio tasks in real-time."""

    def __init__(self, interval: float = 1.0):
        self.interval = interval
        self._monitoring = False
        self._monitor_task: Optional[asyncio.Task] = None

    async def start(self) -> None:
        """Start monitoring tasks."""
        self._monitoring = True
        self._monitor_task = asyncio.create_task(self._monitor_loop())

    async def stop(self) -> None:
        """Stop monitoring tasks."""
        self._monitoring = False
        if self._monitor_task:
            self._monitor_task.cancel()
            try:
                await self._monitor_task
            except asyncio.CancelledError:
                pass

    async def _monitor_loop(self) -> None:
        """Main monitoring loop."""
        while self._monitoring:
            tasks = asyncio.all_tasks()
            print(f"[Monitor] Active tasks: {len(tasks)}")
            await asyncio.sleep(self.interval)
