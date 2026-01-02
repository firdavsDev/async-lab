import asyncio

import uvloop
from bench.runner import run

asyncio.set_event_loop_policy(uvloop.EventLoopPolicy())


async def main():
    duration = await run()
    print(f"uvloop: {duration:.3f}s")


if __name__ == "__main__":
    asyncio.run(main())
