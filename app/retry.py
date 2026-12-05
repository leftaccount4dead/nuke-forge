"""Exponential backoff retry helper."""

from __future__ import annotations

import random
import time
from typing import Callable, TypeVar

T = TypeVar("T")


def with_retry(
    operation: Callable[[int], T],
    attempts: int = 3,
    base_delay: float = 0.2,
    max_delay: float = 10.0,
    should_retry: Callable[[Exception], bool] = lambda _exc: True,
    sleep: Callable[[float], None] = time.sleep,
) -> T:
    if attempts < 1:
        raise ValueError("attempts must be >= 1")
    last: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            return operation(attempt)
        except Exception as exc:  # noqa: BLE001 - caller controls retry policy
            last = exc
            if attempt >= attempts or not should_retry(exc):
                break
            ceiling = min(max_delay, base_delay * (2 ** (attempt - 1)))
            sleep(random.uniform(0, ceiling))
    assert last is not None
    raise last
