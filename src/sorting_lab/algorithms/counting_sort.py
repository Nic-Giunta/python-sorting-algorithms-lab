"""Counting Sort for integers."""

from __future__ import annotations
from collections.abc import Sequence


def counting_sort(data: Sequence[int]) -> list[int]:
    """Return a sorted copy using stable Counting Sort for integers.

    Complexity is O(n + k), where k is the value range. This is efficient only
    when k is not too large relative to n.
    """
    arr = list(data)
    if not arr:
        return []
    if not all(isinstance(x, int) for x in arr):
        raise TypeError("counting_sort supports integers only")
    lo = min(arr)
    hi = max(arr)
    counts = [0] * (hi - lo + 1)
    for x in arr:
        counts[x - lo] += 1
    result: list[int] = []
    for offset, count in enumerate(counts):
        result.extend([offset + lo] * count)
    return result
