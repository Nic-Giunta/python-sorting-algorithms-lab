"""Validation helpers used by tests, CLI, and benchmarks."""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from typing import TypeVar

T = TypeVar("T")


def is_sorted(values: Sequence[T]) -> bool:
    """Return True when *values* is monotonically non-decreasing."""
    return all(values[i] <= values[i + 1] for i in range(len(values) - 1))


def assert_sorted_like(original: Iterable[T], result: Sequence[T]) -> None:
    """Assert that *result* is sorted and is a permutation of *original*.

    The permutation check uses Python's ``sorted`` as the trusted oracle. This is
    appropriate for tests and validation, not as an implementation shortcut for
    the algorithms themselves.
    """
    original_list = list(original)
    assert list(result) == sorted(original_list)


def parse_numeric_csv(data: str) -> list[int | float]:
    """Parse a comma-separated list of integers/floats for CLI usage."""
    if not data.strip():
        return []
    parsed: list[int | float] = []
    for chunk in data.split(','):
        token = chunk.strip()
        if not token:
            continue
        try:
            parsed.append(int(token))
        except ValueError:
            parsed.append(float(token))
    return parsed
