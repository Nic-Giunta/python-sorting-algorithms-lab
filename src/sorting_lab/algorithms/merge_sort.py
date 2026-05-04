"""Recursive and iterative Merge Sort."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def merge(left: Sequence[T], right: Sequence[T]) -> list[T]:
    """Merge two sorted sequences stably."""
    result: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if right[j] < left[i]:
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using stable recursive Merge Sort."""
    arr = list(data)
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    return merge(merge_sort(arr[:mid]), merge_sort(arr[mid:]))


def iterative_merge_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using bottom-up stable Merge Sort."""
    arr = list(data)
    width = 1
    n = len(arr)
    while width < n:
        merged: list[T] = []
        for i in range(0, n, 2 * width):
            merged.extend(merge(arr[i:i + width], arr[i + width:i + 2 * width]))
        arr = merged
        width *= 2
    return arr
