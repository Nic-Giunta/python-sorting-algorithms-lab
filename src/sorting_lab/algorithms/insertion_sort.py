"""Insertion Sort."""

from __future__ import annotations
from collections.abc import MutableSequence, Sequence
from typing import TypeVar

T = TypeVar("T")


def insertion_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using stable Insertion Sort."""
    arr = list(data)
    insertion_sort_in_place(arr, 0, len(arr))
    return arr


def insertion_sort_in_place(arr: MutableSequence[T], left: int = 0, right: int | None = None) -> None:
    """Sort ``arr[left:right]`` in place using stable Insertion Sort."""
    if right is None:
        right = len(arr)
    for i in range(left + 1, right):
        key = arr[i]
        j = i - 1
        while j >= left and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
