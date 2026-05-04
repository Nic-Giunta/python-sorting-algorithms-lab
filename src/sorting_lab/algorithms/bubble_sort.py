"""Bubble Sort variants."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def bubble_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using basic Bubble Sort.

    Bubble Sort repeatedly swaps adjacent out-of-order elements. It is stable
    when equal items are not swapped, but it performs O(n^2) comparisons in the
    average and worst cases.
    """
    arr = list(data)
    n = len(arr)
    for end in range(n - 1, 0, -1):
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
    return arr


def optimized_bubble_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using Bubble Sort with early exit.

    The algorithm stops after a pass with no swaps, making its best case O(n)
    on already sorted input.
    """
    arr = list(data)
    n = len(arr)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        if not swapped:
            break
    return arr
