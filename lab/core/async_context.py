"""Async context managers and utilities."""

import asyncio
import time
from typing import Any, Optional


class AsyncTimer:
    """Context manager for timing async operations."""

    def __init__(self, name: str = "Operation", verbose: bool = True):
        self.name = name
        self.verbose = verbose
        self.start_time: Optional[float] = None
        self.end_time: Optional[float] = None
        self.elapsed: Optional[float] = None

    async def __aenter__(self):
        """Start the timer."""
        self.start_time = time.perf_counter()
        if self.verbose:
            print(f"[{self.name}] Starting...")
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Stop the timer and print results."""
        self.end_time = time.perf_counter()
        self.elapsed = self.end_time - self.start_time

        if self.verbose:
            if exc_type:
                print(f"[{self.name}] Failed after {self.elapsed:.3f}s")
            else:
                print(f"[{self.name}] Completed in {self.elapsed:.3f}s")

        return False  # Don't suppress exceptions

    def __enter__(self):
        """Support synchronous context manager."""
        self.start_time = time.perf_counter()
        if self.verbose:
            print(f"[{self.name}] Starting...")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Stop the timer and print results."""
        self.end_time = time.perf_counter()
        self.elapsed = self.end_time - self.start_time

        if self.verbose:
            if exc_type:
                print(f"[{self.name}] Failed after {self.elapsed:.3f}s")
            else:
                print(f"[{self.name}] Completed in {self.elapsed:.3f}s")

        return False


class AsyncResource:
    """Mock async resource for testing acquire/release patterns."""

    def __init__(
        self, name: str, setup_delay: float = 0.1, teardown_delay: float = 0.1
    ):
        self.name = name
        self.setup_delay = setup_delay
        self.teardown_delay = teardown_delay
        self._active = False

    async def __aenter__(self):
        """Acquire the resource."""
        await asyncio.sleep(self.setup_delay)
        self._active = True
        print(f"[{self.name}] Resource acquired")
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Release the resource."""
        await asyncio.sleep(self.teardown_delay)
        self._active = False
        print(f"[{self.name}] Resource released")
        return False

    async def do_work(self, duration: float = 0.5) -> Any:
        """Simulate work with the resource."""
        if not self._active:
            raise RuntimeError(f"Resource {self.name} not acquired")

        await asyncio.sleep(duration)
        return f"Work completed on {self.name}"
