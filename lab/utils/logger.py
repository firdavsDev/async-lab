"""Logging utilities for async operations."""

import asyncio
import logging
import sys
from functools import wraps
from typing import Optional


def setup_logger(
    name: str = "async-lab",
    level: int = logging.INFO,
    format_string: Optional[str] = None,
) -> logging.Logger:
    """Setup a logger with specified configuration."""
    if format_string is None:
        format_string = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Remove existing handlers
    logger.handlers.clear()

    # Create console handler
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(level)

    # Create formatter
    formatter = logging.Formatter(format_string)
    handler.setFormatter(formatter)

    # Add handler to logger
    logger.addHandler(handler)

    return logger


def log_async_operation(logger: logging.Logger, operation: str):
    """Decorator to log async operation start and completion."""

    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            logger.info(f"Starting: {operation}")
            try:
                result = await func(*args, **kwargs)
                logger.info(f"Completed: {operation}")
                return result
            except Exception as e:
                logger.error(f"Failed: {operation} - {str(e)}")
                raise

        return wrapper

    return decorator


class AsyncLogger:
    """Async-aware logger wrapper."""

    def __init__(self, name: str = "async-lab"):
        self.logger = setup_logger(name)

    async def log_with_task_info(self, level: int, message: str) -> None:
        """Log with information about current task."""
        try:
            task = asyncio.current_task()
            task_name = task.get_name() if task else "unknown"
            self.logger.log(level, f"[{task_name}] {message}")
        except RuntimeError:
            self.logger.log(level, message)

    async def info(self, message: str) -> None:
        """Log info message."""
        await self.log_with_task_info(logging.INFO, message)

    async def debug(self, message: str) -> None:
        """Log debug message."""
        await self.log_with_task_info(logging.DEBUG, message)

    async def warning(self, message: str) -> None:
        """Log warning message."""
        await self.log_with_task_info(logging.WARNING, message)

    async def error(self, message: str) -> None:
        """Log error message."""
        await self.log_with_task_info(logging.ERROR, message)
