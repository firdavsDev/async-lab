import asyncio
import time

TASKS = 50_000


async def noop():
    await asyncio.sleep(0)


async def run():
    start = time.perf_counter()
    await asyncio.gather(*(noop() for _ in range(TASKS)))
    return time.perf_counter() - start
