import asyncio


async def producer(tasks):
    for i in range(100_000):
        tasks.append(i)


async def consumer(tasks):
    while True:
        if tasks:
            tasks.pop()
        else:
            await asyncio.sleep(0)


async def main():
    tasks = []
    await asyncio.gather(
        producer(tasks),
        consumer(tasks),
    )


if __name__ == "__main__":
    asyncio.run(main())
