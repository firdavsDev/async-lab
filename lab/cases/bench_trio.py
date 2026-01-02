import time

import trio

TASKS = 50_000


async def noop():
    await trio.sleep(0)


async def start():
    start = time.perf_counter()
    async with trio.open_nursery() as nursery:
        for _ in range(TASKS):
            nursery.start_soon(noop)
    print(f"trio: {time.perf_counter() - start:.3f}s")


async def main():
    trio.run(start)
