import asyncio

sem = asyncio.Semaphore(1000)


async def worker(n: int):
    async with sem:
        await asyncio.sleep(1)
        return n


async def main():
    tasks = [asyncio.create_task(worker(i)) for i in range(200_000)]
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
