"""Task management utilities for async operations."""

import asyncio
from collections.abc import Coroutine
from typing import Any, Callable, List, Optional


class TaskManager:
    """Manages a collection of asyncio tasks with tracking and cleanup."""

    def __init__(self):
        self.tasks: List[asyncio.Task] = []
        self._running = False

    def create_task(self, coro: Coroutine) -> asyncio.Task:
        """Create and track a new task."""
        task = asyncio.create_task(coro)
        self.tasks.append(task)
        return task

    async def gather(self, return_exceptions: bool = False) -> List[Any]:
        """Gather all tracked tasks."""
        if not self.tasks:
            return []
        return await asyncio.gather(*self.tasks, return_exceptions=return_exceptions)

    async def cancel_all(self) -> None:
        """Cancel all tracked tasks."""
        for task in self.tasks:
            if not task.done():
                task.cancel()

        # Wait for all cancellations to complete
        await asyncio.gather(*self.tasks, return_exceptions=True)
        self.tasks.clear()

    def count_running(self) -> int:
        """Count currently running tasks."""
        return sum(1 for task in self.tasks if not task.done())

    def count_completed(self) -> int:
        """Count completed tasks."""
        return sum(1 for task in self.tasks if task.done())

    async def __aenter__(self):
        """Async context manager entry."""
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit - cleanup tasks."""
        await self.cancel_all()


class TaskPool:
    """Execute tasks with controlled concurrency using a semaphore."""

    def __init__(self, max_concurrency: int = 100):
        self.semaphore = asyncio.Semaphore(max_concurrency)
        self.tasks: List[asyncio.Task] = []

    async def submit(self, coro: Coroutine) -> asyncio.Task:
        """Submit a coroutine with concurrency control."""

        async def bounded_task():
            async with self.semaphore:
                return await coro

        task = asyncio.create_task(bounded_task())
        self.tasks.append(task)
        return task

    async def map(
        self, func: Callable, items: List[Any], return_exceptions: bool = False
    ) -> List[Any]:
        """Map an async function over items with concurrency control."""
        tasks = []
        for item in items:
            task = await self.submit(func(item))
            tasks.append(task)

        return await asyncio.gather(*tasks, return_exceptions=return_exceptions)

    async def gather(self, return_exceptions: bool = False) -> List[Any]:
        """Gather all submitted tasks."""
        if not self.tasks:
            return []
        return await asyncio.gather(*self.tasks, return_exceptions=return_exceptions)

    def count_active(self) -> int:
        """Get number of currently active tasks."""
        return sum(1 for task in self.tasks if not task.done())
