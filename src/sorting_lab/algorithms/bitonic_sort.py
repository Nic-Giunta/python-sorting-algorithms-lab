"""Bitonic Sort."""

from __future__ import annotations
from collections.abc import MutableSequence, Sequence
from typing import TypeVar

from sorting_lab.algorithms.merge_sort import merge_sort

T = TypeVar("T")


def bitonic_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using Bitonic Sort when length is a power of two.

    The canonical sorting network is naturally defined for powers of two. For
    other lengths this implementation falls back to Merge Sort to preserve the
    public contract for arbitrary Python sequences.
    """
    arr = list(data)
    n = len(arr)
    if n <= 1:
        return arr
    if n & (n - 1):
        return merge_sort(arr)
    _bitonic_sort(arr, 0, n, True)
    return arr


def _bitonic_sort(arr: MutableSequence[T], low: int, count: int, ascending: bool) -> None:
    if count > 1:
        k = count // 2
        _bitonic_sort(arr, low, k, True)
        _bitonic_sort(arr, low + k, k, False)
        _bitonic_merge(arr, low, count, ascending)


def _bitonic_merge(arr: MutableSequence[T], low: int, count: int, ascending: bool) -> None:
    if count > 1:
        k = count // 2
        for i in range(low, low + k):
            if (arr[i] > arr[i + k]) == ascending:
                arr[i], arr[i + k] = arr[i + k], arr[i]
        _bitonic_merge(arr, low, k, ascending)
        _bitonic_merge(arr, low + k, k, ascending)
