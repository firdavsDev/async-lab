import asyncio
import time


async def bad_task():
    print("Task started")
    time.sleep(5)  # ❌ blocking
    print("Task finished")


async def main():
    await asyncio.gather(
        bad_task(),
        bad_task(),
    )


if __name__ == "__main__":
    asyncio.run(main())
