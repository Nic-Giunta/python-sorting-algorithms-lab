# Experimental algorithms

This repository implements several experimental candidates. They are best described as **hybrid variants/heuristics**, not as proven new sorting paradigms.

## AdaptiveHybridSort

### Formal idea

Estimate simple input features: local inversion ratio, integer range, duplicate density, and size. Dispatch to a known strategy whose preconditions match the estimate.

```text
if n <= small_threshold: insertion_sort
if estimated_inversions low: run_detection_hybrid_sort
if integer range small: counting_sort
if duplicate density high: three_way_quick_sort
if n large: introsort
else: merge_sort
```

### Scientific status

This is an engineering heuristic composed of known techniques. It may win when the classifier chooses a strong specialized path, but it may lose when diagnostic overhead dominates or thresholds misclassify the input.

## EntropyAwareSort

### Formal idea

Estimate normalized Shannon entropy from observed frequencies and inspect integer range constraints.

```text
if integers and range small: counting_sort
else if non-negative bounded integers: radix_sort
else if entropy low: three_way_quick_sort
else: introsort
```

### Scientific status

This is a distribution-aware hybrid. It can be promising for duplicate-heavy or small-range integer workloads, but it is not a universal comparison sorter.

## RunDetectionHybridSort

### Formal idea

Detect monotone runs, reverse descending runs, extend short runs using insertion sort, then merge runs stably.

```text
runs = []
while input remains:
    detect ascending or descending run
    reverse if descending
    extend to min_run with insertion sort if short
    append run
while more than one run:
    merge adjacent runs stably
```

### Scientific status

This is a simplified TimSort-inspired variant. It is promising as an educational and robust candidate, especially on partially ordered inputs, but it should not be confused with CPython TimSort's mature invariant machinery.

## RunFusion Sort

### Formal idea

Detect natural runs, normalize descending runs, extend short runs, then merge adjacent run groups with a balanced natural-merge schedule.

```text
runs = detect_runs(input)
if one run: return normalized copy
runs = extend_short_runs(runs, minrun)
while more than one run level:
    merge adjacent pairs stably
```

### Scientific status

RunFusion Sort is a research line, not a superiority claim. The current v0 is stable and run-aware, but its "power-like" merge function is only a conservative placeholder for future Powersort-style experiments. See [`../../runfusion_sort.md`](../../runfusion_sort.md).

## Limitazioni e onesta scientifica

The included benchmark is an initial smoke-scale experiment. It is sufficient to verify the framework and catch obvious regressions; it is not sufficient to claim academic novelty or dominance. A stronger validation would require larger datasets, hardware pinning, comparison to optimized external baselines, confidence intervals, adversarial cases, and a literature review.
