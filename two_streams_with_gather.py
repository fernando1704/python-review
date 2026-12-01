import asyncio
from collections.abc import AsyncIterator


async def stream_answer(text: str, delay: float) -> AsyncIterator[str]:
    for word in text.split():
        await asyncio.sleep(delay)
        yield word


async def consume(name: str, text: str, delay: float) -> None:
    async for word in stream_answer(text, delay):
        print(f"{name}: {word}")


async def main() -> None:
    await asyncio.gather(
        consume("A", "one two three", 0.1), consume("B", "alpha beta gamma", 0.25)
    )


asyncio.run(main())
