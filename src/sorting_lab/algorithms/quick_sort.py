"""Quick Sort variants."""

from __future__ import annotations
import random
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def quick_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using deterministic two-way Quick Sort.

    This educational implementation uses the middle element as pivot. It is not
    stable and has O(n^2) worst-case behavior, though the middle pivot avoids the
    simplest already-sorted degeneration.
    """
    arr = list(data)
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    less = [x for x in arr if x < pivot]
    equal = [x for x in arr if not (x < pivot) and not (pivot < x)]
    greater = [x for x in arr if pivot < x]
    return quick_sort(less) + equal + quick_sort(greater)


def randomized_quick_sort(data: Sequence[T], seed: int | None = 0) -> list[T]:
    """Return a sorted copy using randomized Quick Sort.

    A local RNG with a default seed keeps benchmark runs reproducible.
    """
    rng = random.Random(seed)

    def sort(arr: list[T]) -> list[T]:
        if len(arr) <= 1:
            return arr
        pivot = rng.choice(arr)
        less = [x for x in arr if x < pivot]
        equal = [x for x in arr if not (x < pivot) and not (pivot < x)]
        greater = [x for x in arr if pivot < x]
        return sort(less) + equal + sort(greater)

    return sort(list(data))


def three_way_quick_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using Dijkstra-style three-way partitioning."""
    arr = list(data)
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    less: list[T] = []
    equal: list[T] = []
    greater: list[T] = []
    for item in arr:
        if item < pivot:
            less.append(item)
        elif pivot < item:
            greater.append(item)
        else:
            equal.append(item)
    return three_way_quick_sort(less) + equal + three_way_quick_sort(greater)
