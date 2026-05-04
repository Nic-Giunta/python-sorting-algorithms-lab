"""Reproducible benchmark runner for sorting algorithms."""

from __future__ import annotations
import csv
import math
import statistics
from pathlib import Path
from time import perf_counter
from typing import Any

try:
    import yaml
except Exception:  # pragma: no cover - dependency fallback
    yaml = None  # type: ignore[assignment]

from sorting_lab.benchmark.metrics import InstrumentedValue, unwrap_instrumented
from sorting_lab.benchmark.profiler import run_with_peak_memory
from sorting_lab.registry import ALGORITHM_REGISTRY, COMPARISON_COUNT_COMPATIBLE
from sorting_lab.utils.data_generation import generate_dataset

DEFAULT_CONFIG: dict[str, Any] = {
    "seed": 42,
    "repetitions": 3,
    "sizes": [16, 64],
    "datasets": [
        "random_uniform", "already_sorted", "reverse_sorted", "nearly_sorted",
        "many_duplicates", "few_distinct", "with_negatives", "periodic_pattern",
        "sorted_blocks", "long_runs", "short_runs", "all_equal",
        "mostly_equal_with_noise", "gaussian_distribution", "zipf_like", "small_random",
    ],
    "algorithms": list(ALGORITHM_REGISTRY.keys()),
    "timeout_hint_seconds": 2.0,
    "collect_memory": True,
    "estimate_comparisons": True,
    "output_csv": "benchmarks/results/raw/results.csv",
}

SLOW_QUADRATIC = {
    "bubble_sort", "optimized_bubble_sort", "selection_sort", "cocktail_shaker_sort",
    "gnome_sort", "odd_even_sort", "cycle_sort", "pancake_sort", "strand_sort",
}


def load_config(path: str | Path | None) -> dict[str, Any]:
    """Load YAML config or return default benchmark settings."""
    if path is None:
        return dict(DEFAULT_CONFIG)
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(config_path)
    if yaml is None:
        raise RuntimeError("PyYAML is required to load YAML benchmark configs")
    loaded = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    merged = dict(DEFAULT_CONFIG)
    merged.update(loaded)
    return merged


def should_skip(algorithm: str, n: int) -> bool:
    """Avoid benchmark cells likely to be misleadingly slow."""
    return algorithm in SLOW_QUADRATIC and n > 2048


def benchmark_once(algorithm: str, data: list[int], collect_memory: bool = True) -> tuple[float, int | None]:
    """Run one timed benchmark repetition and optional peak memory measurement."""
    fn = ALGORITHM_REGISTRY[algorithm]
    payload = list(data)
    start = perf_counter()
    if collect_memory:
        result, peak = run_with_peak_memory(lambda: fn(payload))
    else:
        result = fn(payload)
        peak = None
    elapsed = perf_counter() - start
    if result != sorted(data):
        raise AssertionError(f"{algorithm} produced incorrect output")
    return elapsed, peak


def estimate_comparisons(algorithm: str, data: list[int]) -> int | None:
    """Estimate comparisons by rerunning compatible algorithms on wrapped values."""
    if algorithm not in COMPARISON_COUNT_COMPATIBLE:
        return None
    InstrumentedValue.reset()
    wrapped = [InstrumentedValue(x) for x in data]
    result = ALGORITHM_REGISTRY[algorithm](wrapped)
    if unwrap_instrumented(result) != sorted(data):
        raise AssertionError(f"{algorithm} produced incorrect instrumented output")
    return InstrumentedValue.comparisons


def run_benchmarks(config_path: str | Path | None = None) -> Path:
    """Run configured benchmarks and write raw CSV results."""
    config = load_config(config_path)
    output_csv = Path(config["output_csv"])
    if config_path is not None and not output_csv.is_absolute():
        output_csv = Path(config_path).resolve().parents[2] / output_csv if "benchmarks/configs" in str(config_path) else Path.cwd() / output_csv
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "algorithm", "dataset", "n", "repetitions", "mean_seconds", "median_seconds",
        "stddev_seconds", "min_seconds", "max_seconds", "comparisons", "peak_memory_bytes",
        "status", "error",
    ]
    rows: list[dict[str, Any]] = []
    seed = int(config["seed"])
    repetitions = int(config["repetitions"])
    collect_memory = bool(config.get("collect_memory", True))
    estimate_comparisons_enabled = bool(config.get("estimate_comparisons", True))
    for dataset in config["datasets"]:
        for n in config["sizes"]:
            samples = [generate_dataset(dataset, int(n), seed + rep) for rep in range(repetitions)]
            for algorithm in config["algorithms"]:
                if should_skip(algorithm, int(n)):
                    rows.append({
                        "algorithm": algorithm, "dataset": dataset, "n": n, "repetitions": 0,
                        "mean_seconds": math.nan, "median_seconds": math.nan, "stddev_seconds": math.nan,
                        "min_seconds": math.nan, "max_seconds": math.nan, "comparisons": "",
                        "peak_memory_bytes": "", "status": "timeout_skipped",
                        "error": "skipped by quadratic guard",
                    })
                    continue
                times: list[float] = []
                memories: list[int] = []
                status = "ok"
                error = ""
                try:
                    for sample in samples:
                        elapsed, peak = benchmark_once(algorithm, sample, collect_memory=collect_memory)
                        times.append(elapsed)
                        if peak is not None:
                            memories.append(peak)
                    comparisons = estimate_comparisons(algorithm, samples[0]) if estimate_comparisons_enabled else None
                except Exception as exc:  # noqa: BLE001 - benchmarks must record failures
                    status = "error"
                    error = repr(exc)
                    comparisons = None
                rows.append({
                    "algorithm": algorithm,
                    "dataset": dataset,
                    "n": n,
                    "repetitions": len(times),
                    "mean_seconds": statistics.fmean(times) if times else math.nan,
                    "median_seconds": statistics.median(times) if times else math.nan,
                    "stddev_seconds": statistics.stdev(times) if len(times) > 1 else 0.0,
                    "min_seconds": min(times) if times else math.nan,
                    "max_seconds": max(times) if times else math.nan,
                    "comparisons": comparisons if comparisons is not None else "",
                    "peak_memory_bytes": statistics.fmean(memories) if memories else "",
                    "status": status,
                    "error": error,
                })
    with output_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    return output_csv


def summarize_to_markdown(results_csv: str | Path, output_md: str | Path) -> Path:
    """Create a compact Markdown ranking table from raw results."""
    import pandas as pd

    df = pd.read_csv(results_csv)
    ok = df[df["status"] == "ok"].copy()
    ranking = ok.groupby("algorithm", as_index=False)["mean_seconds"].mean().sort_values("mean_seconds")
    out = Path(output_md)
    out.parent.mkdir(parents=True, exist_ok=True)
    lines = ["| Rank | Algorithm | Mean seconds |", "|---:|---|---:|"]
    for rank, row in enumerate(ranking.itertuples(index=False), start=1):
        lines.append(f"| {rank} | `{row.algorithm}` | {row.mean_seconds:.8f} |")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out
