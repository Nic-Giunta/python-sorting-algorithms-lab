"""Cycle Sort."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def cycle_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using Cycle Sort.

    Cycle Sort minimizes writes, but it is not stable and remains O(n^2) in
    comparisons. Duplicate handling is included to avoid infinite cycles.
    """
    arr = list(data)
    n = len(arr)
    for cycle_start in range(n - 1):
        item = arr[cycle_start]
        pos = cycle_start
        for i in range(cycle_start + 1, n):
            if arr[i] < item:
                pos += 1
        if pos == cycle_start:
            continue
        while pos < n and not (item < arr[pos] or arr[pos] < item):
            pos += 1
        if pos >= n:
            continue
        arr[pos], item = item, arr[pos]
        while pos != cycle_start:
            pos = cycle_start
            for i in range(cycle_start + 1, n):
                if arr[i] < item:
                    pos += 1
            while pos < n and not (item < arr[pos] or arr[pos] < item):
                pos += 1
            if pos < n:
                arr[pos], item = item, arr[pos]
    return arr
