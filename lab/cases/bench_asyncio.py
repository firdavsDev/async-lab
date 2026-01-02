import asyncio

from bench.runner import run


async def main():
    duration = await run()
    print(f"asyncio: {duration:.3f}s")


if __name__ == "__main__":
    asyncio.run(main())
