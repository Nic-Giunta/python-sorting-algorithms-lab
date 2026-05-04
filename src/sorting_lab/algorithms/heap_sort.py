"""Heap Sort."""

from __future__ import annotations
import heapq
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def heap_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using a binary heap.

    This implementation uses ``heapq`` and O(n) extra memory. In-place heap sort
    is possible, but this version prioritizes readability and a uniform API.
    """
    heap = list(data)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]
