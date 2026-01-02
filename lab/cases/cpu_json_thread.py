import asyncio
import json

payload = json.dumps({"x": "y" * 1000}) * 10_000


def parse():
    json.loads(payload)


async def main():
    await asyncio.gather(
        asyncio.to_thread(parse),
        asyncio.to_thread(parse),
    )


if __name__ == "__main__":
    asyncio.run(main())
