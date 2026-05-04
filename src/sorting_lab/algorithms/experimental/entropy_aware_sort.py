"""EntropyAwareSort: distribution-aware sorting heuristic."""

from __future__ import annotations
import math
from collections import Counter
from collections.abc import Sequence
from typing import TypeVar

from sorting_lab.algorithms.counting_sort import counting_sort
from sorting_lab.algorithms.introsort import introsort
from sorting_lab.algorithms.radix_sort import radix_sort
from sorting_lab.algorithms.quick_sort import three_way_quick_sort

T = TypeVar("T")


def normalized_shannon_entropy(values: Sequence[object]) -> float:
    """Estimate normalized Shannon entropy in [0, 1] from observed frequencies."""
    n = len(values)
    if n <= 1:
        return 0.0
    counts = Counter(values)
    if len(counts) <= 1:
        return 0.0
    entropy = -sum((c / n) * math.log2(c / n) for c in counts.values())
    return entropy / math.log2(len(counts))


def entropy_aware_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using entropy/range-aware strategy selection.

    This is an experimental robust heuristic. It can be fast on duplicate-heavy
    or small-range integer data, but it pays diagnostic overhead and is not
    expected to dominate TimSort on all inputs.
    """
    arr = list(data)
    n = len(arr)
    if n <= 1:
        return arr
    if all(isinstance(x, int) for x in arr):
        lo = min(arr)  # type: ignore[arg-type]
        hi = max(arr)  # type: ignore[arg-type]
        value_range = hi - lo + 1
        if value_range <= max(128, 3 * n):
            return counting_sort(arr)  # type: ignore[arg-type]
        if min(arr) >= 0 and max(arr) <= 10_000_000:
            return radix_sort(arr)  # type: ignore[arg-type]
    entropy = normalized_shannon_entropy(arr)  # type: ignore[arg-type]
    if entropy < 0.65:
        return three_way_quick_sort(arr)
    return introsort(arr)
