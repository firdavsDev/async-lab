import asyncio
import hashlib


def cpu_work():
    data = b"x" * 10_000
    for _ in range(50_000):
        hashlib.sha256(data).digest()


async def main():
    await asyncio.gather(
        asyncio.to_thread(cpu_work),
        asyncio.to_thread(cpu_work),
    )


if __name__ == "__main__":
    asyncio.run(main())
