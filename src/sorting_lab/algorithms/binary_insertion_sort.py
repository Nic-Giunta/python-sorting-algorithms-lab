"""Binary Insertion Sort."""

from __future__ import annotations
from bisect import bisect_right
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def binary_insertion_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using stable Binary Insertion Sort.

    Binary search reduces comparisons for finding insertion positions, but moving
    elements still costs O(n^2) in the worst case.
    """
    arr = list(data)
    for i in range(1, len(arr)):
        item = arr[i]
        pos = bisect_right(arr, item, 0, i)
        for j in range(i, pos, -1):
            arr[j] = arr[j - 1]
        arr[pos] = item
    return arr
