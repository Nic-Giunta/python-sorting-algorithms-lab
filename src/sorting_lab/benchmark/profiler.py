"""Memory profiling helpers."""

from __future__ import annotations
import tracemalloc
from collections.abc import Callable
from typing import TypeVar

T = TypeVar("T")


def run_with_peak_memory(fn: Callable[[], T]) -> tuple[T, int]:
    """Run ``fn`` and return its result with peak traced memory in bytes."""
    tracemalloc.start()
    try:
        result = fn()
        _, peak = tracemalloc.get_traced_memory()
        return result, peak
    finally:
        tracemalloc.stop()
