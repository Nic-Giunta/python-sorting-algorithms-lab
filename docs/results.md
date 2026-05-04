# Initial benchmark results

Generated from `benchmarks/results/raw/results.csv` in this repository.

## Benchmark scope

- Rows: 720
- Successful rows: 720
- Algorithms: 30
- Dataset labels: 12
- Sizes: 16, 64
- Repetitions per cell: 3
- Environment: current local execution environment; no CPU pinning was applied.

This is a conservative smoke-scale benchmark. It validates the harness and gives an initial signal, but it is not sufficient for publication-grade performance claims.

## Fastest algorithm by dataset

| Dataset | Fastest algorithm | Mean seconds |
|---|---|---:|
| `already_sorted` | `timsort` | 0.000006623 |
| `few_distinct` | `timsort` | 0.000006107 |
| `gaussian_distribution` | `timsort` | 0.000008042 |
| `many_duplicates` | `timsort` | 0.000006595 |
| `nearly_sorted` | `timsort` | 0.000006980 |
| `periodic_pattern` | `timsort` | 0.000005357 |
| `random_uniform` | `timsort` | 0.000007303 |
| `reverse_sorted` | `timsort` | 0.000006542 |
| `small_random` | `timsort` | 0.000005008 |
| `sorted_blocks` | `timsort` | 0.000007594 |
| `with_negatives` | `timsort` | 0.000011378 |
| `zipf_like` | `timsort` | 0.000006653 |

## Average robustness ranking

Robustness here means lowest mean runtime averaged over all benchmark cells in the initial configuration. It does not include external baselines beyond Python TimSort and the algorithms implemented here.

| Rank | Algorithm | Mean seconds |
|---:|---|---:|
| 1 | `timsort` | 0.000007015 |
| 2 | `tournament_sort` | 0.000025241 |
| 3 | `heap_sort` | 0.000028076 |
| 4 | `shell_sort` | 0.000043243 |
| 5 | `introsort` | 0.000051253 |
| 6 | `comb_sort` | 0.000057027 |
| 7 | `insertion_sort` | 0.000057892 |
| 8 | `run_detection_hybrid_sort` | 0.000060276 |
| 9 | `strand_sort` | 0.000094159 |
| 10 | `adaptive_hybrid_sort` | 0.000098348 |
| 11 | `binary_insertion_sort` | 0.000101400 |
| 12 | `cocktail_shaker_sort` | 0.000119928 |
| 13 | `selection_sort` | 0.000124550 |
| 14 | `tree_sort` | 0.000125812 |
| 15 | `optimized_bubble_sort` | 0.000126078 |
| 16 | `radix_sort` | 0.000129414 |
| 17 | `bucket_sort` | 0.000142908 |
| 18 | `gnome_sort` | 0.000143642 |
| 19 | `bubble_sort` | 0.000176196 |
| 20 | `three_way_quick_sort` | 0.000180653 |
| 21 | `quick_sort` | 0.000225859 |
| 22 | `randomized_quick_sort` | 0.000238429 |
| 23 | `cycle_sort` | 0.000243242 |
| 24 | `counting_sort` | 0.000328424 |
| 25 | `bitonic_sort` | 0.000340178 |
| 26 | `pancake_sort` | 0.000403161 |
| 27 | `iterative_merge_sort` | 0.000431603 |
| 28 | `entropy_aware_sort` | 0.000563168 |
| 29 | `merge_sort` | 0.000572096 |
| 30 | `odd_even_sort` | 0.000699361 |

## Experimental algorithms

| Experimental algorithm | Rank | Mean seconds | Interpretation |
|---|---:|---:|---|
| `run_detection_hybrid_sort` | 8 | 0.000060276 | best experimental result in this run; simplified TimSort-like variant |
| `adaptive_hybrid_sort` | 10 | 0.000098348 | competitive but behind several classic baselines |
| `entropy_aware_sort` | 28 | 0.000563168 | diagnostic overhead high in this small benchmark |

## Interpretation

`Timsort` was fastest for every dataset in this small run. That result is credible but not surprising because Python's `sorted()` is implemented in optimized C and is stable/adaptive. None of the experimental algorithms should be described as better than TimSort based on this evidence.

`RunDetectionHybridSort` is the most promising experimental implementation in this run, ranking highest among the three experimental candidates. However, it is best described as a simplified TimSort-inspired hybrid, not as a fundamentally new algorithm.

`AdaptiveHybridSort` shows that simple dispatching can be competitive, but thresholds need larger validation. `EntropyAwareSort` paid visible diagnostic overhead in this small benchmark and did not perform well enough to justify stronger claims.

## Lower-bound implications

The experimental comparison-based paths cannot beat the general `Ω(n log n)` lower bound for arbitrary comparison sorting. Improvements can only come from constants, adaptivity to input structure, or moving to non-comparison assumptions such as bounded integer ranges.

## Limitations

- Input sizes are intentionally small to include slow O(n²) algorithms.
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
