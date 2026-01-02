import asyncio

queue = asyncio.Queue(maxsize=1000)


async def producer():
    for i in range(100_000):
        await queue.put(i)


async def consumer():
    while True:
        item = await queue.get()
        queue.task_done()


async def main():
    await asyncio.gather(
        producer(),
        consumer(),
    )


if __name__ == "__main__":
    asyncio.run(main())
