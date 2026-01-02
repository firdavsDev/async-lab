"""Memory tracking utilities."""

import asyncio
import sys
from typing import Any, Optional


class MemoryTracker:
    """Track memory usage during async operations."""

    def __init__(self, name: str = "Operation"):
        self.name = name
        self.start_memory: Optional[int] = None
        self.end_memory: Optional[int] = None
        self.peak_memory: Optional[int] = None

    def _get_size(self, obj: Any) -> int:
        """Get approximate size of an object."""
        return sys.getsizeof(obj)

    def _get_current_tasks_memory(self) -> int:
        """Estimate memory used by current tasks."""
        tasks = asyncio.all_tasks()
        return sum(self._get_size(task) for task in tasks)

    async def __aenter__(self):
        """Start tracking."""
        self.start_memory = self._get_current_tasks_memory()
        self.peak_memory = self.start_memory
        print(f"[{self.name}] Starting memory: ~{self.start_memory:,} bytes")
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Stop tracking and report."""
        self.end_memory = self._get_current_tasks_memory()

        delta = self.end_memory - self.start_memory
        delta_sign = "+" if delta >= 0 else ""

        print(f"[{self.name}] Ending memory: ~{self.end_memory:,} bytes")
        print(f"[{self.name}] Memory delta: {delta_sign}{delta:,} bytes")

        return False

    def update_peak(self) -> None:
        """Update peak memory if current is higher."""
        current = self._get_current_tasks_memory()
        if current > self.peak_memory:
            self.peak_memory = current


def get_task_count() -> int:
    """Get current number of asyncio tasks."""
    return len(asyncio.all_tasks())


def print_task_info() -> None:
    """Print information about current tasks."""
    tasks = asyncio.all_tasks()
    print(f"\nCurrent Tasks: {len(tasks)}")

    for i, task in enumerate(tasks, 1):
        status = "done" if task.done() else "running"
        print(f"  {i}. {task.get_name()} - {status}")
