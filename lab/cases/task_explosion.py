import asyncio


async def worker(n: int):
    await asyncio.sleep(10)
    return n


async def main():
    tasks = []

    for i in range(200_000):
        tasks.append(asyncio.create_task(worker(i)))

    print(f"Created {len(tasks)} tasks")
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
