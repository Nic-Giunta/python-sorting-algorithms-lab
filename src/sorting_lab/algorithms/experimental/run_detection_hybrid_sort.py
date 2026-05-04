"""RunDetectionHybridSort: a simplified TimSort-inspired stable hybrid."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

from sorting_lab.algorithms.insertion_sort import insertion_sort_in_place
from sorting_lab.algorithms.merge_sort import merge

T = TypeVar("T")


def run_detection_hybrid_sort(data: Sequence[T], min_run: int = 32) -> list[T]:
    """Return a sorted copy by detecting natural runs and merging them stably.

    Descending runs are reversed, short runs are extended and sorted with
    insertion sort, and runs are merged left-to-right. This is an experimental
    simplification of known TimSort ideas, not a claim of novelty equivalent to
    CPython's production implementation.
    """
    arr = list(data)
    n = len(arr)
    if n <= 1:
        return arr
    runs: list[list[T]] = []
    i = 0
    while i < n:
        start = i
        i += 1
        if i == n:
            run = arr[start:i]
        elif arr[i] < arr[i - 1]:
            while i < n and arr[i] < arr[i - 1]:
                i += 1
            run = list(reversed(arr[start:i]))
        else:
            while i < n and not (arr[i] < arr[i - 1]):
                i += 1
            run = arr[start:i]
        if len(run) < min_run:
            end = min(n, start + min_run)
            run = arr[start:end]
            insertion_sort_in_place(run)
            i = end
        runs.append(run)
    while len(runs) > 1:
        merged_runs: list[list[T]] = []
        for idx in range(0, len(runs), 2):
            if idx + 1 < len(runs):
                merged_runs.append(merge(runs[idx], runs[idx + 1]))
            else:
                merged_runs.append(runs[idx])
        runs = merged_runs
    return runs[0]
