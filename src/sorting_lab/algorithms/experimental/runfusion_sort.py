"""RunFusion Sort: experimental stable natural merge sorting prototype.

This module implements the conservative v0 of RunFusion Sort. It borrows the
well-established idea of natural run detection from TimSort-like algorithms, but
the merge policy below is intentionally described as "power-like" rather than a
complete Powersort implementation.

Implemented now:
* ascending and strictly descending run detection;
* in-place reversal of descending runs inside the copied working array;
* stable insertion extension for short runs;
* stable adjacent merges that preserve left-run priority for equivalent items.

Experimental placeholders:
* true Powersort power computation;
* adaptive galloping;
* duplicate-aware and cache-aware merge specializations;
* optional metrics and numeric fast paths.

Those placeholders require separate correctness arguments and reproducible
benchmarks before the implementation can make stronger claims.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import TypeVar

T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class Run:
    """Half-open interval ``[start, end)`` detected in the working array."""

    start: int
    end: int
    descending: bool = False


def compute_minrun(n: int) -> int:
    """Return a TimSort-style minrun value for an input of length ``n``.

    For positive ``n`` the result is ``n`` when ``n < 64`` and otherwise lies in
    ``[32, 64]``. ``n == 0`` returns ``1`` so callers that validate minrun values
    can treat the result as always positive; ``runfusion_sort`` returns before
    using it on empty inputs.
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if n <= 1:
        return 1

    remainder = 0
    while n >= 64:
        remainder |= n & 1
        n >>= 1
    return n + remainder


def _insertion_sort_range(arr: list[T], left: int, right: int) -> None:
    """Stably sort ``arr[left:right]`` using only ``__lt__`` comparisons."""
    for i in range(left + 1, right):
        key = arr[i]
        j = i - 1
        while j >= left and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def _detect_runs(arr: list[T]) -> list[Run]:
    """Detect natural runs and normalize descending runs in ``arr``.

    Descending runs are strictly descending. Equal elements therefore remain in
    ascending/non-descending runs and are never reversed against each other.
    """
    runs: list[Run] = []
    n = len(arr)
    i = 0
    while i < n:
        start = i
        i += 1
        if i == n:
            runs.append(Run(start, i))
            break

        if arr[i] < arr[i - 1]:
            while i < n and arr[i] < arr[i - 1]:
                i += 1
            arr[start:i] = list(reversed(arr[start:i]))
            runs.append(Run(start, i, descending=True))
        else:
            while i < n and not (arr[i] < arr[i - 1]):
                i += 1
            runs.append(Run(start, i))

    return runs


def _extend_short_runs(arr: list[T], runs: list[Run], min_run: int) -> list[Run]:
    """Extend short runs to at least ``min_run`` items when possible.

    The returned intervals are non-overlapping, adjacent, and sorted in the
    working array. When an extension cuts into a following natural run, the
    remaining suffix of that natural run is still sorted and becomes the next
    candidate interval.
    """
    if min_run <= 0:
        raise ValueError("min_run must be positive")
    if not runs:
        return []

    n = len(arr)
    extended: list[Run] = []
    position = 0
    run_index = 0

    while position < n:
        while run_index < len(runs) and runs[run_index].end <= position:
            run_index += 1

        natural_end = runs[run_index].end if run_index < len(runs) else n
        end = natural_end
        if end - position < min_run:
            end = min(position + min_run, n)
            _insertion_sort_range(arr, position, end)

        extended.append(Run(position, end))
        position = end

    return extended


def _stable_merge(left: list[T], right: list[T]) -> list[T]:
    """Merge two sorted runs stably.

    Taking from ``right`` only when ``right[j] < left[i]`` gives the left run
    priority for equivalent items and works for objects that define ``__lt__``
    without defining the full rich-comparison set.
    """
    merged: list[T] = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if right[j] < left[i]:
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def _merge_runs_power_like(runs: list[list[T]]) -> list[T]:
    """Merge sorted adjacent runs using a balanced natural-merge schedule.

    This is not Powersort. It preserves run order and merges adjacent runs in
    levels, which avoids the worst left-to-right imbalance of a naive fold while
    staying simple enough for the v0 correctness story. A future Powersort-like
    version should replace this function with explicit node-power computation
    and benchmark-backed analysis.
    """
    if not runs:
        return []

    current = list(runs)
    while len(current) > 1:
        next_level: list[list[T]] = []
        for idx in range(0, len(current), 2):
            if idx + 1 < len(current):
                next_level.append(_stable_merge(current[idx], current[idx + 1]))
            else:
                next_level.append(current[idx])
        current = next_level
    return current[0]


def runfusion_sort(data: Sequence[T], *, min_run: int | None = None) -> list[T]:
    """Return a stably sorted copy using the RunFusion v0 prototype.

    The public contract matches the rest of the repository: the input sequence is
    copied first and is never mutated. With the default bounded minrun policy,
    already sorted or reverse-sorted inputs are handled in linear time after run
    detection, and the merge phase has the usual stable merge-sort bound.
    """
    arr = list(data)
    n = len(arr)
    if n <= 1:
        return arr

    effective_min_run = compute_minrun(n) if min_run is None else min_run
    if effective_min_run <= 0:
        raise ValueError("min_run must be positive")

    runs = _detect_runs(arr)
    if len(runs) == 1:
        return arr

    runs = _extend_short_runs(arr, runs, effective_min_run)
    materialized = [arr[run.start:run.end] for run in runs]
    return _merge_runs_power_like(materialized)
