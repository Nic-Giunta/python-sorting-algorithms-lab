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


def long_runs(n: int, seed: int) -> list[int]:
    """Return a list made of relatively long ascending or descending runs."""
    rng = random.Random(seed)
    values: list[int] = []
    while len(values) < n:
        remaining = n - len(values)
        low = max(1, n // 8)
        high = max(low, n // 3)
        length = min(remaining, rng.randint(low, high))
        start = rng.randint(-3 * max(n, 1), 3 * max(n, 1))
        block = list(range(start, start + length))
        if rng.random() < 0.35:
            block.reverse()
        values.extend(block)
    return values


def short_runs(n: int, seed: int) -> list[int]:
    """Return many short monotone runs."""
    rng = random.Random(seed)
    values: list[int] = []
    descending = bool(seed & 1)
    while len(values) < n:
        remaining = n - len(values)
        length = min(remaining, rng.randint(1, min(8, max(1, remaining))))
        start = rng.randint(-2 * max(n, 1), 2 * max(n, 1))
        block = list(range(start, start + length))
        if descending:
            block.reverse()
        values.extend(block)
        descending = not descending
    return values


def irregular_runs(n: int, seed: int) -> list[int]:
    """Return monotone runs with irregular lengths and directions."""
    rng = random.Random(seed)
    values: list[int] = []
    max_run = max(2, int(n ** 0.5) + 5)
    while len(values) < n:
        remaining = n - len(values)
        length = min(remaining, rng.randint(1, max_run))
        start = rng.randint(-4 * max(n, 1), 4 * max(n, 1))
        block = list(range(start, start + length))
        if rng.random() < 0.5:
            block.reverse()
        values.extend(block)
    return values


def organ_pipe(n: int, seed: int) -> list[int]:
    """Return values that increase toward the center and then decrease."""
    return [min(i, n - 1 - i) for i in range(n)]


def sawtooth(n: int, seed: int) -> list[int]:
    """Return a repeated increasing ramp pattern."""
    if n <= 0:
        return []
    rng = random.Random(seed)
    base_period = max(2, int(n ** 0.5))
    period = min(n, base_period + rng.randint(0, min(5, base_period)))
    return [i % period for i in range(n)]


def all_equal(n: int, seed: int) -> list[int]:
    """Return a list where every value is identical."""
    return [seed % 17 - 8 for _ in range(n)]


def mostly_equal_with_noise(n: int, seed: int) -> list[int]:
    """Return mostly identical values with deterministic sparse noise."""
    if n <= 0:
        return []
    rng = random.Random(seed)
    base = rng.randint(-3, 3)
    values = [base for _ in range(n)]
    noisy_positions = rng.sample(range(n), k=min(n, max(1, n // 20)))
    for position in noisy_positions:
        noise = base
        while noise == base:
            noise = rng.randint(base - max(n, 1), base + max(n, 1))
        values[position] = noise
    return values


def adversarial_runs(n: int, seed: int) -> list[int]:
    """Return short alternating runs with duplicate-heavy boundaries."""
    rng = random.Random(seed)
    values: list[int] = []
    descending = True
    lengths = [2, 3, 5, 8, 13]
    while len(values) < n:
        remaining = n - len(values)
        length = min(remaining, rng.choice(lengths))
        start = rng.randint(-max(n, 1), max(n, 1))
        block = list(range(start, start + length))
        if descending:
            block.reverse()
        if values and rng.random() < 0.4:
            block[0] = values[-1]
        values.extend(block)
        descending = not descending
    return values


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
    "long_runs": long_runs,
    "short_runs": short_runs,
    "irregular_runs": irregular_runs,
    "organ_pipe": organ_pipe,
    "sawtooth": sawtooth,
    "all_equal": all_equal,
    "mostly_equal_with_noise": mostly_equal_with_noise,
    "adversarial_runs": adversarial_runs,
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
