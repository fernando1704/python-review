import asyncio
from collections.abc import AsyncIterator

from course_app.errors import LLMTimeoutError


async def stream_answer(text: str, delay: float) -> AsyncIterator[str]:

    for word in text.split():
        await asyncio.sleep(delay)
        yield word


async def print_stream(text: str, delay: float, timeout: float) -> None:
    try:
        async with asyncio.timeout(timeout):
            async for word in stream_answer(text, delay):
                print(word, end=" ", flush=True)
    except TimeoutError as e:
        raise LLMTimeoutError(f"Text took more than {timeout}s") from e


async def main() -> None:

    try:
        await print_stream("This is a new text again", 0.3, 1)
    except LLMTimeoutError as e:
        print()
        print(e)


asyncio.run(main())
