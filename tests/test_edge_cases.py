from __future__ import annotations

import pytest

from sorting_lab.algorithms.counting_sort import counting_sort
from sorting_lab.algorithms.radix_sort import radix_sort
from sorting_lab.algorithms.bucket_sort import bucket_sort
from sorting_lab.registry import get_algorithm


def test_unknown_algorithm_has_helpful_error() -> None:
    with pytest.raises(ValueError):
        get_algorithm("not_real")


def test_integer_specific_sorts_reject_non_integer_values() -> None:
    with pytest.raises(TypeError):
        counting_sort([1.2, 3.4])  # type: ignore[list-item]
    with pytest.raises(TypeError):
        radix_sort([1, 2.5])  # type: ignore[list-item]


def test_bucket_sort_accepts_floats() -> None:
    assert bucket_sort([0.3, -1.2, 0.3, 2.0]) == [-1.2, 0.3, 0.3, 2.0]
