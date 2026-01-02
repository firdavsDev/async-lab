import asyncio
import json

payload = json.dumps({"x": "y" * 1000}) * 10_000


async def parse():
    json.loads(payload)


async def main():
    await asyncio.gather(
        parse(),
        parse(),
    )


if __name__ == "__main__":
    asyncio.run(main())
