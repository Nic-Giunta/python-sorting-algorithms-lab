"""Odd-Even Sort."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def odd_even_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using Odd-Even transposition sort."""
    arr = list(data)
    sorted_flag = False
    while not sorted_flag:
        sorted_flag = True
        for i in range(1, len(arr) - 1, 2):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                sorted_flag = False
        for i in range(0, len(arr) - 1, 2):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                sorted_flag = False
    return arr
