import asyncio
import hashlib
from concurrent.futures import ThreadPoolExecutor


def cpu_work():
    data = b"x" * 10_000
    for _ in range(50_000):
        hashlib.sha256(data).digest()


async def main():
    loop = asyncio.get_running_loop()

    with ThreadPoolExecutor(max_workers=2) as pool:
        await asyncio.gather(
            loop.run_in_executor(pool, cpu_work),
            loop.run_in_executor(pool, cpu_work),
        )


if __name__ == "__main__":
    asyncio.run(main())
