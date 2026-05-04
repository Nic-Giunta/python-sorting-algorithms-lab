"""Selection Sort."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def selection_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using Selection Sort.

    Selection Sort repeatedly chooses the minimum remaining item. It performs
    O(n^2) comparisons regardless of input order and is generally not stable.
    """
    arr = list(data)
    n = len(arr)
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr
