"""Metric helpers for benchmark instrumentation."""

from __future__ import annotations
from dataclasses import dataclass
from functools import total_ordering
from typing import Any, ClassVar


@dataclass(slots=True)
class ExecutionMetrics:
    """Aggregate metrics for one algorithm/dataset/size benchmark cell."""

    mean_seconds: float
    median_seconds: float
    stddev_seconds: float
    min_seconds: float
    max_seconds: float
    comparisons: float | None
    peak_memory_bytes: float | None
    repetitions: int
    status: str = "ok"
    error: str = ""


@total_ordering
@dataclass(frozen=True, slots=True)
class InstrumentedValue:
    """Comparable wrapper that counts comparison operations at class level."""

    value: Any
    comparisons: ClassVar[int] = 0

    @classmethod
    def reset(cls) -> None:
        cls.comparisons = 0

    def _cmp_value(self, other: object) -> Any:
        if isinstance(other, InstrumentedValue):
            return other.value
        return other

    def __lt__(self, other: object) -> bool:
        type(self).comparisons += 1
        return self.value < self._cmp_value(other)

    def __eq__(self, other: object) -> bool:
        type(self).comparisons += 1
        return self.value == self._cmp_value(other)

    def __hash__(self) -> int:
        return hash(self.value)


def unwrap_instrumented(values: list[InstrumentedValue]) -> list[Any]:
    """Extract raw values from instrumented wrappers."""
    return [item.value for item in values]
