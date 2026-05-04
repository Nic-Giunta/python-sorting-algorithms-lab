"""Shell Sort."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def shell_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using Shell Sort with Ciura-like gaps."""
    arr = list(data)
    n = len(arr)
    gaps = [701, 301, 132, 57, 23, 10, 4, 1]
    gaps = [gap for gap in gaps if gap < n] or [1]
    for gap in gaps:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
    return arr
