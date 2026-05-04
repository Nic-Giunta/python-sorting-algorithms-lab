"""Small timing primitives used by the benchmark runner."""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
from time import perf_counter_ns
from typing import Iterator


@dataclass(slots=True)
class TimerResult:
    """Elapsed wall-clock time recorded in nanoseconds."""

    elapsed_ns: int = 0

    @property
    def elapsed_seconds(self) -> float:
        """Elapsed wall-clock time in seconds."""
        return self.elapsed_ns / 1_000_000_000


@contextmanager
def high_resolution_timer() -> Iterator[TimerResult]:
    """Measure a code block using ``time.perf_counter_ns``."""
    result = TimerResult()
    start = perf_counter_ns()
    try:
        yield result
    finally:
        result.elapsed_ns = perf_counter_ns() - start
