"""Reproducible input dataset generation for sorting benchmarks."""

from __future__ import annotations

import random
from collections.abc import Callable

DatasetFactory = Callable[[int, int], list[int]]


def random_uniform(n: int, seed: int) -> list[int]:
    """Return ``n`` integers sampled uniformly from a broad range."""
    rng = random.Random(seed)
    return [rng.randint(-10 * max(n, 1), 10 * max(n, 1)) for _ in range(n)]


def already_sorted(n: int, seed: int) -> list[int]:
    """Return a sorted increasing list."""
    return list(range(n))


def reverse_sorted(n: int, seed: int) -> list[int]:
    """Return a decreasing list."""
    return list(range(n, 0, -1))


def nearly_sorted(n: int, seed: int) -> list[int]:
    """Return a sorted list with a small number of random local disruptions."""
    rng = random.Random(seed)
    values = list(range(n))
    swaps = max(1, n // 20) if n else 0
    for _ in range(swaps):
        i = rng.randrange(n) if n else 0
        j = min(n - 1, max(0, i + rng.randint(-3, 3))) if n else 0
        values[i], values[j] = values[j], values[i]
    return values


def many_duplicates(n: int, seed: int) -> list[int]:
    """Return a list with high duplicate density."""
    rng = random.Random(seed)
    alphabet = max(2, int(n ** 0.5))
    return [rng.randint(0, alphabet - 1) for _ in range(n)]


def few_distinct(n: int, seed: int) -> list[int]:
    """Return a list drawn from only five values."""
    rng = random.Random(seed)
    return [rng.choice([-2, -1, 0, 1, 2]) for _ in range(n)]


def small_random(n: int, seed: int) -> list[int]:
    """Return a small-list scenario; the benchmark still passes a chosen ``n``."""
    return random_uniform(min(n, 32), seed)


def medium_random(n: int, seed: int) -> list[int]:
    """Return a medium-list scenario."""
    return random_uniform(n, seed)


def large_random(n: int, seed: int) -> list[int]:
    """Return a large-list scenario."""
    return random_uniform(n, seed)


def with_negatives(n: int, seed: int) -> list[int]:
    """Return integers centered around zero."""
    rng = random.Random(seed)
    return [rng.randint(-n, n) for _ in range(n)]


def periodic_pattern(n: int, seed: int) -> list[int]:
    """Return a list with repeated periodic structure."""
    period = [3, 1, 4, 1, 5, 9, 2, 6]
    return [period[i % len(period)] for i in range(n)]


def sorted_blocks(n: int, seed: int) -> list[int]:
    """Return concatenated sorted blocks whose global order is disrupted."""
    rng = random.Random(seed)
    block_size = max(4, int(n ** 0.5))
    blocks = [list(range(start, min(start + block_size, n))) for start in range(0, n, block_size)]
    rng.shuffle(blocks)
    return [x for block in blocks for x in block]


def gaussian_distribution(n: int, seed: int) -> list[int]:
    """Return rounded Gaussian-like integer samples."""
    rng = random.Random(seed)
    sigma = max(1.0, n / 6)
    return [int(rng.gauss(0, sigma)) for _ in range(n)]


def zipf_like(n: int, seed: int) -> list[int]:
    """Return an approximate Zipf-like discrete distribution without NumPy."""
    rng = random.Random(seed)
    ranks = list(range(1, max(2, int(n ** 0.5)) + 1))
    weights = [1.0 / rank for rank in ranks]
    total = sum(weights)
    cumulative: list[float] = []
    acc = 0.0
    for weight in weights:
        acc += weight / total
        cumulative.append(acc)
    values: list[int] = []
    for _ in range(n):
        u = rng.random()
        for idx, threshold in enumerate(cumulative):
            if u <= threshold:
                values.append(idx)
                break
    return values


DATASET_FACTORIES: dict[str, DatasetFactory] = {
    "random_uniform": random_uniform,
    "already_sorted": already_sorted,
    "reverse_sorted": reverse_sorted,
    "nearly_sorted": nearly_sorted,
    "many_duplicates": many_duplicates,
    "few_distinct": few_distinct,
    "small_random": small_random,
    "medium_random": medium_random,
    "large_random": large_random,
    "with_negatives": with_negatives,
    "periodic_pattern": periodic_pattern,
    "sorted_blocks": sorted_blocks,
    "gaussian_distribution": gaussian_distribution,
    "zipf_like": zipf_like,
}


def generate_dataset(name: str, n: int, seed: int = 42) -> list[int]:
    """Generate a named dataset with deterministic seed."""
    try:
        return DATASET_FACTORIES[name](n, seed)
    except KeyError as exc:
        available = ", ".join(sorted(DATASET_FACTORIES))
        raise ValueError(f"unknown dataset {name!r}; available: {available}") from exc
