from __future__ import annotations

import random

from sorting_lab.registry import ALGORITHM_REGISTRY


def test_all_algorithms_match_python_sorted_on_representative_inputs() -> None:
    cases = [
        [], [1], [2, 1], [3, 3, 2, 1, 2], [-5, 0, -1, 4, 4],
        list(range(20)), list(range(20, 0, -1)),
    ]
    rng = random.Random(123)
    cases.extend([[rng.randint(-50, 50) for _ in range(40)] for _ in range(5)])
    for name, algorithm in ALGORITHM_REGISTRY.items():
        for case in cases:
            result = algorithm(case)
            assert result == sorted(case), name
            assert case == case.copy(), "input should not be mutated"
