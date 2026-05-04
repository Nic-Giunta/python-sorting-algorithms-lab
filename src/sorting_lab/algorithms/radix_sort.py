"""LSD Radix Sort for integers."""

from __future__ import annotations
from collections.abc import Sequence


def _radix_non_negative(values: list[int]) -> list[int]:
    if not values:
        return []
    exp = 1
    max_value = max(values)
    output = values[:]
    while max_value // exp > 0:
        buckets = [[] for _ in range(10)]
        for number in output:
            buckets[(number // exp) % 10].append(number)
        output = [number for bucket in buckets for number in bucket]
        exp *= 10
    return output


def radix_sort(data: Sequence[int]) -> list[int]:
    """Return a sorted copy using stable LSD Radix Sort for base-10 integers.

    Negative values are handled by sorting their absolute values separately.
    """
    arr = list(data)
    if not all(isinstance(x, int) for x in arr):
        raise TypeError("radix_sort supports integers only")
    negatives = [-x for x in arr if x < 0]
    non_negatives = [x for x in arr if x >= 0]
    sorted_negatives = [-x for x in reversed(_radix_non_negative(negatives))]
    return sorted_negatives + _radix_non_negative(non_negatives)
