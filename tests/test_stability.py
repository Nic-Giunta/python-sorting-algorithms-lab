from __future__ import annotations

from dataclasses import dataclass

from sorting_lab.registry import ALGORITHM_REGISTRY, ALGORITHM_SPECS


@dataclass(frozen=True)
class Record:
    key: int
    tag: str

    def __lt__(self, other: "Record") -> bool:
        return self.key < other.key

    def __le__(self, other: "Record") -> bool:
        return self.key <= other.key

    def __gt__(self, other: "Record") -> bool:
        return self.key > other.key

    def __ge__(self, other: "Record") -> bool:
        return self.key >= other.key


def test_declared_stable_comparison_sorts_preserve_equal_order() -> None:
    records = [Record(2, "a"), Record(1, "b"), Record(2, "c"), Record(1, "d"), Record(2, "e")]
    expected_by_key = ["b", "d", "a", "c", "e"]
    unsupported = {"counting_sort", "radix_sort", "bucket_sort"}
    for name, spec in ALGORITHM_SPECS.items():
        if not spec.stable or name in unsupported:
            continue
        result = ALGORITHM_REGISTRY[name](records)
        assert [record.tag for record in result] == expected_by_key, name
