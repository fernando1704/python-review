import asyncio

from course_app.errors import LLMTimeoutError
from course_app.timing import Timer


async def ask_llm(question: str, delay: float = 1.0) -> str:
    await asyncio.sleep(delay)  # simula 1s esperando o Ollama
    return f"answer to {question!r}"


async def ask_with_timeout(question: str, delay: float, timeout: float) -> str:
    try:
        return await asyncio.wait_for(ask_llm(question, delay), timeout=timeout)
    except TimeoutError as e:
        raise LLMTimeoutError(
            f"LLM did not respond within {timeout}s (question: {question!r})"
        ) from e


async def ask_many(questions: list[str]) -> list[str]:
    return await asyncio.gather(*[ask_llm(q) for q in questions])


async def main() -> None:

    try:
        fast_response = await ask_with_timeout("fast question", delay=0.5, timeout=1)
        print(fast_response)

        with Timer("Measuring timeout"):
            await ask_with_timeout("slow question s", delay=2, timeout=1)
    except LLMTimeoutError as e:
        print(e)


asyncio.run(main())
