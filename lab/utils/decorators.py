"""Useful decorators for async operations."""

import asyncio
import time
from functools import wraps
from typing import Any, Callable, Optional


def async_timed(func: Callable) -> Callable:
    """Decorator to time async function execution."""

    @wraps(func)
    async def wrapper(*args, **kwargs) -> Any:
        start = time.perf_counter()
        try:
            result = await func(*args, **kwargs)
            return result
        finally:
            elapsed = time.perf_counter() - start
            print(f"{func.__name__} took {elapsed:.3f}s")

    return wrapper


def async_retry(
    max_attempts: int = 3,
    delay: float = 1.0,
    backoff: float = 2.0,
    exceptions: tuple = (Exception,),
) -> Callable:
    """Decorator to retry async function on failure."""

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs) -> Any:
            current_delay = delay
            last_exception = None

            for attempt in range(max_attempts):
                try:
                    return await func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_attempts - 1:
                        print(
                            f"{func.__name__} failed (attempt {attempt + 1}/{max_attempts}), "
                            f"retrying in {current_delay:.1f}s..."
                        )
                        await asyncio.sleep(current_delay)
                        current_delay *= backoff
                    else:
                        print(f"{func.__name__} failed after {max_attempts} attempts")

            raise last_exception

        return wrapper

    return decorator


def async_timeout(seconds: float) -> Callable:
    """Decorator to add timeout to async function."""

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs) -> Any:
            try:
                return await asyncio.wait_for(func(*args, **kwargs), timeout=seconds)
            except asyncio.TimeoutError:
                print(f"{func.__name__} timed out after {seconds}s")
                raise

        return wrapper

    return decorator


def log_exceptions(func: Callable) -> Callable:
    """Decorator to log exceptions from async functions."""

    @wraps(func)
    async def wrapper(*args, **kwargs) -> Any:
        try:
            return await func(*args, **kwargs)
        except Exception as e:
            print(f"Exception in {func.__name__}: {type(e).__name__}: {str(e)}")
            raise

    return wrapper


def rate_limit(calls: int, period: float) -> Callable:
    """Decorator to rate limit async function calls."""
    min_interval = period / calls
    last_called = [0.0]

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs) -> Any:
            elapsed = time.perf_counter() - last_called[0]
            if elapsed < min_interval:
                await asyncio.sleep(min_interval - elapsed)

            last_called[0] = time.perf_counter()
            return await func(*args, **kwargs)

        return wrapper

    return decorator
