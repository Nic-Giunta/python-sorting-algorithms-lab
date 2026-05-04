# Additional algorithm notes

This page documents algorithms whose detailed behavior is also represented in code, tests, registry metadata, and README tables.

## `optimized_bubble_sort` — Optimized Bubble Sort

- Family: exchange
- Best/average/worst: `O(n)` / `O(n^2)` / `O(n^2)`
- Space: `O(1)`
- Stable: `True`
- Adaptive: `True`
- Comparison-based: `True`
- Notes: Stops after a no-swap pass.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `binary_insertion_sort` — Binary Insertion Sort

- Family: insertion
- Best/average/worst: `O(n log n) comparisons, O(n^2) moves` / `O(n^2)` / `O(n^2)`
- Space: `O(1)`
- Stable: `True`
- Adaptive: `True`
- Comparison-based: `True`
- Notes: Binary search reduces comparisons but not shifts.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `iterative_merge_sort` — Iterative Merge Sort

- Family: merge
- Best/average/worst: `O(n log n)` / `O(n log n)` / `O(n log n)`
- Space: `O(n)`
- Stable: `True`
- Adaptive: `False`
- Comparison-based: `True`
- Notes: Bottom-up merge sort.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `randomized_quick_sort` — Randomized Quick Sort

- Family: partition
- Best/average/worst: `O(n log n)` / `O(n log n)` / `O(n^2)`
- Space: `O(n log n)`
- Stable: `False`
- Adaptive: `False`
- Comparison-based: `True`
- Notes: Random pivot reduces structured bad cases probabilistically.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `three_way_quick_sort` — Three-Way Quick Sort

- Family: partition
- Best/average/worst: `O(n log n)` / `O(n log n)` / `O(n^2)`
- Space: `O(n log n)`
- Stable: `False`
- Adaptive: `True`
- Comparison-based: `True`
- Notes: Good when duplicates are common.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `cocktail_shaker_sort` — Cocktail Shaker Sort

- Family: exchange
- Best/average/worst: `O(n)` / `O(n^2)` / `O(n^2)`
- Space: `O(1)`
- Stable: `True`
- Adaptive: `True`
- Comparison-based: `True`
- Notes: Bidirectional bubble sort.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `comb_sort` — Comb Sort

- Family: exchange
- Best/average/worst: `O(n log n) empirical` / `subquadratic empirical` / `O(n^2)`
- Space: `O(1)`
- Stable: `False`
- Adaptive: `True`
- Comparison-based: `True`
- Notes: Improves bubble sort by removing turtles.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `gnome_sort` — Gnome Sort

- Family: exchange/insertion
- Best/average/worst: `O(n)` / `O(n^2)` / `O(n^2)`
- Space: `O(1)`
- Stable: `True`
- Adaptive: `True`
- Comparison-based: `True`
- Notes: Insertion-sort-like adjacent swaps.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `odd_even_sort` — Odd-Even Sort

- Family: exchange/network
- Best/average/worst: `O(n)` / `O(n^2)` / `O(n^2)`
- Space: `O(1)`
- Stable: `True`
- Adaptive: `True`
- Comparison-based: `True`
- Notes: Parallel sorting-network analogue.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `cycle_sort` — Cycle Sort

- Family: cycle
- Best/average/worst: `O(n^2)` / `O(n^2)` / `O(n^2)`
- Space: `O(1)`
- Stable: `False`
- Adaptive: `False`
- Comparison-based: `True`
- Notes: Minimizes writes.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `bitonic_sort` — Bitonic Sort

- Family: sorting network
- Best/average/worst: `O(log^2 n) depth` / `O(n log^2 n) work` / `O(n log^2 n) work`
- Space: `O(log n)`
- Stable: `False`
- Adaptive: `False`
- Comparison-based: `True`
- Notes: Useful in parallel/network settings; fallback for non-powers of two.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `pancake_sort` — Pancake Sort

- Family: prefix reversal
- Best/average/worst: `O(n^2)` / `O(n^2)` / `O(n^2)`
- Space: `O(1)`
- Stable: `False`
- Adaptive: `False`
- Comparison-based: `True`
- Notes: Constrained operation model.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `strand_sort` — Strand Sort

- Family: merge
- Best/average/worst: `O(n)` / `O(n^2)` / `O(n^2)`
- Space: `O(n)`
- Stable: `True`
- Adaptive: `True`
- Comparison-based: `True`
- Notes: Good when long natural strands exist.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `tree_sort` — Tree Sort

- Family: tree
- Best/average/worst: `O(n log n)` / `O(n log n)` / `O(n^2)`
- Space: `O(n)`
- Stable: `False`
- Adaptive: `False`
- Comparison-based: `True`
- Notes: Unbalanced BST; degrades on sorted input.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.

## `tournament_sort` — Tournament Sort

- Family: selection/tournament
- Best/average/worst: `O(n log n)` / `O(n log n)` / `O(n log n)`
- Space: `O(n)`
- Stable: `False`
- Adaptive: `False`
- Comparison-based: `True`
- Notes: Heap-backed tournament implementation.

### Pseudocode sketch

```text
copy input
apply the algorithm-specific transformation implemented in src/sorting_lab/algorithms
return sorted output
```

### Scientific caution

Use this algorithm only under the conditions described by its metadata. For general Python sorting, `timsort` remains the strongest baseline in this repository.
