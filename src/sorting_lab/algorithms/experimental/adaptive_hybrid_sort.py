"""AdaptiveHybridSort: heuristic hybrid based on simple input diagnostics."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

from sorting_lab.algorithms.counting_sort import counting_sort
from sorting_lab.algorithms.insertion_sort import insertion_sort
from sorting_lab.algorithms.introsort import introsort
from sorting_lab.algorithms.merge_sort import merge_sort
from sorting_lab.algorithms.quick_sort import three_way_quick_sort
from sorting_lab.algorithms.experimental.run_detection_hybrid_sort import run_detection_hybrid_sort

T = TypeVar("T")


def _sample_inversion_ratio(arr: Sequence[T], sample_limit: int = 2048) -> float:
    if len(arr) < 2:
        return 0.0
    step = max(1, len(arr) // sample_limit)
    indices = range(0, len(arr) - 1, step)
    total = 0
    inversions = 0
    for i in indices:
        total += 1
        if arr[i] > arr[i + 1]:
            inversions += 1
    return inversions / max(total, 1)


def adaptive_hybrid_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using a diagnostic-driven hybrid strategy.

    Decision policy:
    * tiny or nearly sorted inputs use insertion/run-aware sorting;
    * integer inputs with a small range may use Counting Sort;
    * duplicate-heavy inputs use three-way quicksort;
    * large generic inputs use IntroSort; otherwise Merge Sort.
    """
    arr = list(data)
    n = len(arr)
    if n <= 32:
        return insertion_sort(arr)
    inversion_ratio = _sample_inversion_ratio(arr)
    if inversion_ratio <= 0.05:
        return run_detection_hybrid_sort(arr, min_run=32)
    if arr and all(isinstance(x, int) for x in arr):
        lo = min(arr)
        hi = max(arr)
        value_range = hi - lo + 1
        if value_range <= max(256, 4 * n):
            return counting_sort(arr)  # type: ignore[arg-type]
    try:
        distinct_ratio = len(set(arr)) / n  # type: ignore[arg-type]
    except TypeError:
        distinct_ratio = 1.0
    if distinct_ratio <= 0.25:
        return three_way_quick_sort(arr)
    if n >= 1024:
        return introsort(arr)
    return merge_sort(arr)
