"""Tournament Sort."""

from __future__ import annotations
import heapq
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def tournament_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using a heap-backed tournament abstraction.

    A full winner-tree implementation is useful pedagogically. This compact
    implementation uses Python's binary heap as the tournament data structure.
    """
    heap = list(data)
    heapq.heapify(heap)
    result: list[T] = []
    while heap:
        result.append(heapq.heappop(heap))
    return result
