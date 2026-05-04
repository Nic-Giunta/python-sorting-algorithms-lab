"""Strand Sort."""

from __future__ import annotations
from collections.abc import Sequence
from typing import TypeVar

from sorting_lab.algorithms.merge_sort import merge

T = TypeVar("T")


def strand_sort(data: Sequence[T]) -> list[T]:
    """Return a sorted copy using Strand Sort."""
    input_list = list(data)
    result: list[T] = []
    while input_list:
        strand = [input_list.pop(0)]
        i = 0
        while i < len(input_list):
            if strand[-1] <= input_list[i]:
                strand.append(input_list.pop(i))
            else:
                i += 1
        result = merge(result, strand)
    return result
