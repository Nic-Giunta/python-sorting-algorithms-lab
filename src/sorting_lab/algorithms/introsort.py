"""IntroSort: quicksort with depth-limited heap-sort fallback."""

from __future__ import annotations
import math
from collections.abc import MutableSequence, Sequence
from typing import TypeVar

from sorting_lab.algorithms.heap_sort import heap_sort
from sorting_lab.algorithms.insertion_sort import insertion_sort_in_place

T = TypeVar("T")


def introsort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using a simple IntroSort implementation."""
    arr = list(data)
    max_depth = 2 * math.floor(math.log2(len(arr))) if len(arr) > 1 else 0
    _introsort(arr, 0, len(arr), max_depth)
    return arr


def _introsort(arr: MutableSequence[T], start: int, end: int, depth_limit: int) -> None:
    size = end - start
    if size <= 16:
        insertion_sort_in_place(arr, start, end)
        return
    if depth_limit == 0:
        arr[start:end] = heap_sort(arr[start:end])
        return
    pivot_index = _partition(arr, start, end)
    _introsort(arr, start, pivot_index, depth_limit - 1)
    _introsort(arr, pivot_index + 1, end, depth_limit - 1)


def _partition(arr: MutableSequence[T], start: int, end: int) -> int:
    mid = start + (end - start) // 2
    pivot = arr[mid]
    arr[mid], arr[end - 1] = arr[end - 1], arr[mid]
    store = start
    for i in range(start, end - 1):
        if arr[i] < pivot:
            arr[store], arr[i] = arr[i], arr[store]
            store += 1
    arr[store], arr[end - 1] = arr[end - 1], arr[store]
    return store
