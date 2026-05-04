"""Pancake Sort."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def pancake_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using Pancake Sort with prefix reversals."""
    arr = list(data)
    for size in range(len(arr), 1, -1):
        max_idx = 0
        for i in range(1, size):
            if arr[max_idx] < arr[i]:
                max_idx = i
        if max_idx == size - 1:
            continue
        if max_idx != 0:
            arr[:max_idx + 1] = reversed(arr[:max_idx + 1])
        arr[:size] = reversed(arr[:size])
    return arr
