# Sorting algorithms overview

Sorting transforms a sequence into non-decreasing order under a comparison or a key-derived order. This repository uses a deliberately uniform API: algorithms return a new list and do not mutate the caller's input. Some internal implementations are in-place, but the public contract is functional for safer testing and benchmarking.

## Core definitions

- **Comparison-based sorting** obtains ordering information only by comparing pairs of elements.
- **Non-comparison sorting** exploits additional assumptions, such as bounded integer ranges or digit decompositions.
- **Stability** means equal-key elements keep their original relative order.
- **Adaptive sorting** improves when the input already contains order, low entropy, many duplicates, or long runs.
- **In-place sorting** uses O(1) or O(log n) auxiliary storage apart from recursion; this repository reports both theoretical in-place behavior and implementation-level choices.

## Scientific stance

The project treats experimental algorithms as hypotheses. A credible claim requires correctness, asymptotic analysis, reproducible benchmarks, strong baselines, and explicit failure modes. TimSort is always included because Python's `sorted` is a highly optimized production baseline.
