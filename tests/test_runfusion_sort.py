from __future__ import annotations

import random
from dataclasses import dataclass

import pytest

from sorting_lab.algorithms.experimental.runfusion_sort import (
    Run,
    _detect_runs,
    compute_minrun,
    runfusion_sort,
)
from sorting_lab.registry import ALGORITHM_REGISTRY, ALGORITHM_SPECS
from sorting_lab.utils.data_generation import DATASET_FACTORIES, generate_dataset


NEW_RUN_DATASETS = [
    "long_runs",
    "short_runs",
    "irregular_runs",
    "organ_pipe",
    "sawtooth",
    "all_equal",
    "mostly_equal_with_noise",
    "adversarial_runs",
]


@dataclass(frozen=True)
class LtOnlyRecord:
    key: int
    tag: str

    def __lt__(self, other: LtOnlyRecord) -> bool:
        return self.key < other.key


def test_runfusion_sort_matches_sorted_on_representative_inputs() -> None:
    rng = random.Random(2026)
    cases = [
        [],
        [1],
        [3, 2, 1],
        [3, 3, 2, 1, 2],
        [-5, 0, -1, 4, 4],
        list(range(50)),
        list(range(50, 0, -1)),
        [rng.randint(-100, 100) for _ in range(200)],
    ]
    for case in cases:
        assert runfusion_sort(case) == sorted(case)


def test_runfusion_sort_does_not_mutate_input() -> None:
    data = [5, 3, 1, 4, 2, 2]
    original = list(data)

    result = runfusion_sort(data)

    assert result == [1, 2, 2, 3, 4, 5]
    assert data == original
    assert result is not data


def test_runfusion_sort_is_stable_with_lt_only_records() -> None:
    records = [
        LtOnlyRecord(2, "a"),
        LtOnlyRecord(1, "b"),
        LtOnlyRecord(2, "c"),
        LtOnlyRecord(1, "d"),
        LtOnlyRecord(2, "e"),
        LtOnlyRecord(1, "f"),
    ]

    result = runfusion_sort(records, min_run=2)

    assert [record.tag for record in result] == ["b", "d", "f", "a", "c", "e"]


def test_detect_runs_uses_half_open_intervals_and_reverses_descending_runs() -> None:
    values = [5, 4, 3, 3, 1, 2]

    runs = _detect_runs(values)

    assert runs == [Run(0, 3, descending=True), Run(3, 5, descending=True), Run(5, 6)]
    assert values == [3, 4, 5, 1, 3, 2]


def test_compute_minrun_returns_positive_reasonable_values() -> None:
    assert compute_minrun(0) == 1
    assert compute_minrun(1) == 1
    assert compute_minrun(32) == 32
    assert compute_minrun(63) == 63
    assert compute_minrun(64) == 32
    for n in [2, 16, 31, 65, 127, 1024, 100_000]:
        value = compute_minrun(n)
        assert value > 0
        if n >= 64:
            assert 32 <= value <= 64


def test_compute_minrun_rejects_negative_lengths() -> None:
    with pytest.raises(ValueError):
        compute_minrun(-1)


def test_new_run_datasets_are_registered_deterministic_and_integer_lists() -> None:
    for name in NEW_RUN_DATASETS:
        assert name in DATASET_FACTORIES
        first = generate_dataset(name, 128, seed=123)
        second = generate_dataset(name, 128, seed=123)
        assert first == second
        assert len(first) == 128
        assert all(isinstance(value, int) for value in first)


def test_registry_contains_runfusion_sort_with_expected_metadata() -> None:
    assert ALGORITHM_REGISTRY["runfusion_sort"] is runfusion_sort
    spec = ALGORITHM_SPECS["runfusion_sort"]
    assert spec.name == "RunFusion Sort"
    assert spec.family == "experimental hybrid"
    assert spec.best == "O(n)"
    assert spec.average == "O(n log n)"
    assert spec.worst == "O(n log n)"
    assert spec.space == "O(n)"
    assert spec.stable is True
    assert spec.in_place_internal is False
    assert spec.adaptive is True
    assert spec.comparison_based is True
    assert "no superiority claim" in spec.notes
