# Python Sorting Algorithms Lab

A professional, reproducible Python 3.11+ laboratory for classic sorting algorithms, benchmark methodology, visualization, and experimental hybrid sorting research.

The repository is designed for correctness first. It does **not** claim that any experimental algorithm is universally superior. Every result in `docs/results.md` is derived from the raw CSV produced by the benchmark runner.

## Goals

- Implement classic and less common sorting algorithms with a uniform Python API.
- Provide tests that compare every implementation with Python `sorted()`.
- Benchmark algorithms on multiple input distributions without timing dataset generation.
- Generate raw CSV files, Markdown ranking tables, and SVG plots from raw results.
- Explore experimental hybrid candidates while clearly distinguishing variants, heuristics, and true novelty claims.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e .[dev]
```

## CLI usage

```bash
python -m sorting_lab.cli sort --algorithm quick_sort --data "5,3,1,4,2"
python -m sorting_lab.cli generate --dataset nearly_sorted --n 32 --seed 42
python -m sorting_lab.cli benchmark --config benchmarks/configs/benchmark_config.yaml
python -m sorting_lab.cli plot --input benchmarks/results/raw/results.csv
python -m sorting_lab.cli export --input benchmarks/results/raw/results.csv
```

The installed console script is also available:

```bash
sorting-lab sort --algorithm timsort --data "9,7,3,1"
```

## Python API example

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("three_way_quick_sort")
print(sort([5, 3, 5, 1, 3]))
```

All public sorting functions return a new sorted list and leave the input sequence unmodified.

## Tests

```bash
PYTHONPATH=src pytest -q
```

The test suite covers empty lists, singleton lists, duplicates, negative numbers, already sorted input, reverse input, random input, stability for implementations declared stable, CLI behavior, benchmark primitives, and the experimental algorithms.

## Benchmarks and plots

```bash
PYTHONPATH=src python benchmarks/run_all.py
```

This writes:

- `benchmarks/results/raw/results.csv`
- `benchmarks/results/tables/summary.md`
- `benchmarks/results/plots/*.svg`

The default config is deliberately conservative (`n = 16, 64`) so that every algorithm, including O(n²) educational algorithms, can be exercised quickly. For larger experiments, edit `benchmarks/configs/benchmark_config.yaml` and keep the timeout/skip guard for quadratic algorithms.

## Algorithm summary

| Algorithm | Family | Best | Average | Worst | Space | Stable | Adaptive |
|---|---|---:|---:|---:|---:|---:|---:|
| `bubble_sort` | exchange | O(n) | O(n^2) | O(n^2) | O(1) | yes | no |
| `optimized_bubble_sort` | exchange | O(n) | O(n^2) | O(n^2) | O(1) | yes | yes |
| `selection_sort` | selection | O(n^2) | O(n^2) | O(n^2) | O(1) | no | no |
| `insertion_sort` | insertion | O(n) | O(n^2) | O(n^2) | O(1) | yes | yes |
| `binary_insertion_sort` | insertion | O(n log n) comparisons, O(n^2) moves | O(n^2) | O(n^2) | O(1) | yes | yes |
| `merge_sort` | merge | O(n log n) | O(n log n) | O(n log n) | O(n) | yes | no |
| `iterative_merge_sort` | merge | O(n log n) | O(n log n) | O(n log n) | O(n) | yes | no |
| `quick_sort` | partition | O(n log n) | O(n log n) | O(n^2) | O(n log n) | no | no |
| `randomized_quick_sort` | partition | O(n log n) | O(n log n) | O(n^2) | O(n log n) | no | no |
| `three_way_quick_sort` | partition | O(n log n) | O(n log n) | O(n^2) | O(n log n) | no | yes |
| `heap_sort` | selection/heap | O(n log n) | O(n log n) | O(n log n) | O(n) | no | no |
| `shell_sort` | gap insertion | depends on gaps | roughly subquadratic | O(n^2) | O(1) | no | yes |
| `counting_sort` | non-comparison | O(n + k) | O(n + k) | O(n + k) | O(n + k) | yes | no |
| `radix_sort` | non-comparison | O(d(n+b)) | O(d(n+b)) | O(d(n+b)) | O(n+b) | yes | no |
| `bucket_sort` | distribution | O(n+k) | distribution-dependent | O(n^2) | O(n+k) | yes | no |
| `timsort` | hybrid | O(n) | O(n log n) | O(n log n) | O(n) | yes | yes |
| `introsort` | hybrid | O(n log n) | O(n log n) | O(n log n) | O(log n) | no | no |
| `cocktail_shaker_sort` | exchange | O(n) | O(n^2) | O(n^2) | O(1) | yes | yes |
| `comb_sort` | exchange | O(n log n) empirical | subquadratic empirical | O(n^2) | O(1) | no | yes |
| `gnome_sort` | exchange/insertion | O(n) | O(n^2) | O(n^2) | O(1) | yes | yes |
| `odd_even_sort` | exchange/network | O(n) | O(n^2) | O(n^2) | O(1) | yes | yes |
| `cycle_sort` | cycle | O(n^2) | O(n^2) | O(n^2) | O(1) | no | no |
| `bitonic_sort` | sorting network | O(log^2 n) depth | O(n log^2 n) work | O(n log^2 n) work | O(log n) | no | no |
| `pancake_sort` | prefix reversal | O(n^2) | O(n^2) | O(n^2) | O(1) | no | no |
| `strand_sort` | merge | O(n) | O(n^2) | O(n^2) | O(n) | yes | yes |
| `tree_sort` | tree | O(n log n) | O(n log n) | O(n^2) | O(n) | no | no |
| `tournament_sort` | selection/tournament | O(n log n) | O(n log n) | O(n log n) | O(n) | no | no |
| `adaptive_hybrid_sort` | experimental hybrid | input-dependent | input-dependent | O(n log n) except counting path O(n+k) | O(n+k) | no | yes |
| `entropy_aware_sort` | experimental hybrid | input-dependent | input-dependent | O(n log n) except integer paths | O(n+k) | no | yes |
| `run_detection_hybrid_sort` | experimental hybrid | O(n) | O(n log n) | O(n log n) | O(n) | yes | yes |
| `runfusion_sort` | experimental hybrid | O(n) | O(n log n) | O(n log n) | O(n) | yes | yes |

## Initial results

The included initial benchmark run is intentionally small. In that run, `timsort` was fastest for every dataset label. This is not surprising: Python's `sorted()`/`list.sort()` is a mature, stable, adaptive implementation in C. The best experimental candidate in the small run was `run_detection_hybrid_sort`, but it is a simplified TimSort-like variant, not a newly proven superior algorithm.

Read the full report in [`docs/results.md`](docs/results.md).

## Experimental algorithms

### AdaptiveHybridSort

A heuristic dispatcher that samples inversions, detects small integer ranges, estimates duplicate density, and chooses among insertion/run-aware sorting, counting sort, three-way quicksort, IntroSort, or merge sort.

### EntropyAwareSort

A distribution-aware strategy that estimates value entropy and integer range. It can select counting/radix paths for integer data or three-way partitioning for duplicate-heavy data.

### RunDetectionHybridSort

A stable simplified TimSort-inspired algorithm that detects ascending/descending runs, reverses descending runs, extends short runs with insertion sort, and merges runs stably.

### RunFusion Sort

An experimental stable run-fusion merge sort research prototype. The v0 implementation detects natural ascending and strictly descending runs, extends short runs with stable insertion sort, and merges adjacent runs with a balanced natural-merge policy. It is documented in [`docs/runfusion_sort.md`](docs/runfusion_sort.md) and is not a demonstration of superiority over TimSort.

## Scientific disclaimer

An algorithm can be called better only under stated conditions and with evidence. Required evidence includes correctness, theoretical complexity, reproducible benchmark scripts, comparison against strong baselines, stable results across input distributions, robust worst-case analysis, and no severe regressions. The experimental algorithms here are candidates for study, not final claims.

## Roadmap

- Add CI with pytest and benchmark smoke tests.
- Add optional NumPy-backed dataset generation for larger statistical experiments.
- Add richer operation-count instrumentation for swaps and moves.
- Compare against additional industrial baselines where licensing and packaging allow it.
- Run large-scale benchmarks on pinned hardware and publish full environment metadata.

## Contributing

Contributions should include tests, documentation updates, and benchmark evidence for performance-sensitive changes. Avoid claims like "best" or "fastest" unless the claim is scoped to a documented dataset and benchmark configuration.

## License

MIT. See [`LICENSE`](LICENSE).
