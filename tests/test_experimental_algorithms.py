from __future__ import annotations

import random

from sorting_lab.algorithms.experimental.adaptive_hybrid_sort import adaptive_hybrid_sort
from sorting_lab.algorithms.experimental.entropy_aware_sort import entropy_aware_sort, normalized_shannon_entropy
from sorting_lab.algorithms.experimental.run_detection_hybrid_sort import run_detection_hybrid_sort
from sorting_lab.algorithms.experimental.runfusion_sort import runfusion_sort


def test_experimental_algorithms_match_sorted() -> None:
    rng = random.Random(999)
    cases = [
        [], [1], list(range(100)), list(range(100, 0, -1)),
        [rng.randint(-10, 10) for _ in range(200)],
        [1, 1, 1, 2, 2, 0, 0, 3] * 10,
    ]
    algorithms = [
        adaptive_hybrid_sort,
        entropy_aware_sort,
        run_detection_hybrid_sort,
        runfusion_sort,
    ]
    for algorithm in algorithms:
        for case in cases:
            assert algorithm(case) == sorted(case)


def test_entropy_estimator_bounds() -> None:
    assert normalized_shannon_entropy([1, 1, 1]) == 0.0
    value = normalized_shannon_entropy([1, 2, 3, 4])
    assert 0.99 <= value <= 1.0
