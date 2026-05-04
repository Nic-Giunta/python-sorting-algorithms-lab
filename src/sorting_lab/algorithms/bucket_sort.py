"""Bucket Sort for numeric values."""

from __future__ import annotations
from collections.abc import Sequence
from numbers import Real


def bucket_sort(data: Sequence[Real], bucket_count: int | None = None) -> list[Real]:
    """Return a sorted copy using Bucket Sort.

    Bucket Sort is distribution-sensitive. This implementation is intended for
    numeric values and uses insertion-style sorting inside buckets via ``sorted``
    as a local bucket primitive, not as the whole algorithm.
    """
    arr = list(data)
    if len(arr) <= 1:
        return arr
    if not all(isinstance(x, Real) for x in arr):
        raise TypeError("bucket_sort supports real numeric values only")
    lo = min(arr)
    hi = max(arr)
    if lo == hi:
        return arr
    m = bucket_count or max(1, int(len(arr) ** 0.5))
    buckets: list[list[Real]] = [[] for _ in range(m)]
    span = float(hi - lo)
    for value in arr:
        index = min(m - 1, int(((value - lo) / span) * m))
        buckets[index].append(value)
    result: list[Real] = []
    for bucket in buckets:
        result.extend(sorted(bucket))
    return result
