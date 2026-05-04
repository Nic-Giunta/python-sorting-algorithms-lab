# Initial benchmark results

Generated from `benchmarks/results/raw/results.csv` in this repository.

## Benchmark scope

- Rows: 992
- Successful rows: 992
- Algorithms: 31
- Dataset labels: 16
- Sizes: 16, 64
- Repetitions per cell: 3
- Environment: current local execution environment; no CPU pinning was applied.

This is a conservative smoke-scale benchmark. It validates the harness and gives
an initial signal, but it is not sufficient for publication-grade performance
claims.

## Fastest algorithm by dataset

| Dataset | Fastest algorithm | Mean seconds |
|---|---|---:|
| `all_equal` | `timsort` | 0.000003033 |
| `already_sorted` | `timsort` | 0.000003200 |
| `few_distinct` | `timsort` | 0.000003633 |
| `gaussian_distribution` | `timsort` | 0.000003567 |
| `long_runs` | `timsort` | 0.000003467 |
| `many_duplicates` | `timsort` | 0.000003500 |
| `mostly_equal_with_noise` | `timsort` | 0.000003133 |
| `nearly_sorted` | `timsort` | 0.000003100 |
| `periodic_pattern` | `timsort` | 0.000003300 |
| `random_uniform` | `timsort` | 0.000004300 |
| `reverse_sorted` | `timsort` | 0.000003167 |
| `short_runs` | `timsort` | 0.000003300 |
| `small_random` | `timsort` | 0.000003533 |
| `sorted_blocks` | `timsort` | 0.000003433 |
| `with_negatives` | `timsort` | 0.000003733 |
| `zipf_like` | `timsort` | 0.000003367 |

## Average robustness ranking

Robustness here means lowest mean runtime averaged over all benchmark cells in
the initial configuration. It does not include external baselines beyond Python
TimSort and the algorithms implemented here.

| Rank | Algorithm | Mean seconds |
|---:|---|---:|
| 1 | `timsort` | 0.00000493 |
| 2 | `tournament_sort` | 0.00001850 |
| 3 | `heap_sort` | 0.00001976 |
| 4 | `shell_sort` | 0.00003097 |
| 5 | `introsort` | 0.00003667 |
| 6 | `insertion_sort` | 0.00003780 |
| 7 | `run_detection_hybrid_sort` | 0.00003943 |
| 8 | `comb_sort` | 0.00003954 |
| 9 | `strand_sort` | 0.00006655 |
| 10 | `binary_insertion_sort` | 0.00007660 |
| 11 | `adaptive_hybrid_sort` | 0.00007829 |
| 12 | `cocktail_shaker_sort` | 0.00008034 |
| 13 | `entropy_aware_sort` | 0.00008697 |
| 14 | `optimized_bubble_sort` | 0.00008993 |
| 15 | `runfusion_sort` | 0.00009264 |
| 16 | `gnome_sort` | 0.00009271 |
| 17 | `selection_sort` | 0.00009535 |
| 18 | `bucket_sort` | 0.00009899 |
| 19 | `radix_sort` | 0.00009925 |
| 20 | `odd_even_sort` | 0.00010240 |
| 21 | `bubble_sort` | 0.00011726 |
| 22 | `tree_sort` | 0.00012127 |
| 23 | `three_way_quick_sort` | 0.00013705 |
| 24 | `iterative_merge_sort` | 0.00016168 |
| 25 | `quick_sort` | 0.00016314 |
| 26 | `randomized_quick_sort` | 0.00017667 |
| 27 | `cycle_sort` | 0.00019608 |
| 28 | `counting_sort` | 0.00021861 |
| 29 | `merge_sort` | 0.00027907 |
| 30 | `pancake_sort` | 0.00030014 |
| 31 | `bitonic_sort` | 0.00032726 |

## Experimental algorithms

| Experimental algorithm | Rank | Mean seconds | Interpretation |
|---|---:|---:|---|
| `run_detection_hybrid_sort` | 7 | 0.000039425 | highest-ranked experimental algorithm in this smoke run |
| `adaptive_hybrid_sort` | 11 | 0.000078295 | competitive in this small config, but still heuristic |
| `entropy_aware_sort` | 13 | 0.000086966 | diagnostic overhead is visible at this scale |
| `runfusion_sort` | 15 | 0.000092636 | new stable research prototype; no superiority claim |

## Interpretation

`timsort` was fastest for every dataset in this small run. That result is
credible but not surprising because Python's `sorted()` is implemented in
optimized C and is stable/adaptive. None of the experimental algorithms should
be described as better than TimSort based on this evidence.

`RunFusion Sort` is now included in the smoke benchmark and completed all 32
configured cells with status `ok`. Its rank in this run is an implementation
signal only, not a conclusion about the research direction.

## Lower-bound implications

The experimental comparison-based paths cannot beat the general
`Omega(n log n)` lower bound for arbitrary comparison sorting. Improvements can
only come from constants, adaptivity to input structure, or moving to
non-comparison assumptions such as bounded integer ranges.

## Limitations

- Input sizes are intentionally small to include slow O(n^2) algorithms.
- No CPU affinity, thermal control, or dedicated benchmarking host was used.
- The benchmark uses Python-level implementations, so interpreter overhead is substantial.
- Swap/move counts are not yet instrumented uniformly; comparison counts are estimated only where compatible.
- External production baselines beyond CPython TimSort are not included.

## Next steps for academic validation

1. Expand sizes with timeout guards for quadratic algorithms.
2. Add confidence intervals and statistical significance tests.
3. Pin hardware, Python version, OS, CPU governor, and dependency versions.
4. Compare against optimized external baselines where licensing permits.
5. Add adversarial datasets for quicksort/tree-based degeneration and run-stack stress cases.
6. Formalize threshold selection for experimental hybrids or replace thresholds with learned/validated policies.
