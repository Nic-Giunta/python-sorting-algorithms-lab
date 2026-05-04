"""Wrapper around Python's production TimSort implementation."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def timsort(data: Sequence[T]) -> list[T]:
    """Return ``sorted(data)`` using CPython's highly optimized stable TimSort.

    Python's ``list.sort`` and ``sorted`` use TimSort: a stable, adaptive hybrid
    merge sort that detects natural runs and exploits existing order.
    """
    return sorted(data)
