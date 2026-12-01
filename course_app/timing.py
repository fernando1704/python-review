import functools
import time


class Timer:
    def __init__(self, label: str) -> None:
        self.start: float = 0.0
        self.elapsed: float = 0.0
        self.label = label

    def __enter__(self) -> "Timer":
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        self.elapsed = time.perf_counter() - self.start
        print(f"{self.label} took {self.elapsed:.2f}s")
        return False


def with_timing(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} took {elapsed:.3f}s")
        return result

    return wrapper
