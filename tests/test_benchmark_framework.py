from __future__ import annotations

from sorting_lab.benchmark.runner import benchmark_once, estimate_comparisons
from sorting_lab.utils.data_generation import generate_dataset


def test_benchmark_once_validates_output() -> None:
    data = generate_dataset("random_uniform", 16, 123)
    elapsed, peak = benchmark_once("merge_sort", data, collect_memory=False)
    assert elapsed >= 0
    assert peak is None


def test_comparison_estimation_available_for_merge_sort() -> None:
    data = [3, 2, 1]
    comparisons = estimate_comparisons("merge_sort", data)
    assert comparisons is not None
    assert comparisons > 0
