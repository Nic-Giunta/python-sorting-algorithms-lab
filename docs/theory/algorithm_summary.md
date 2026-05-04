# Algorithm summary

| Algorithm | Best | Average | Worst | Stable | Notes |
|---|---:|---:|---:|---:|---|
| `bubble_sort` | O(n) | O(n^2) | O(n^2) | True | Educational; slow on large inputs. |
| `optimized_bubble_sort` | O(n) | O(n^2) | O(n^2) | True | Stops after a no-swap pass. |
| `selection_sort` | O(n^2) | O(n^2) | O(n^2) | False | Few swaps, many comparisons. |
| `insertion_sort` | O(n) | O(n^2) | O(n^2) | True | Strong on tiny or nearly sorted data. |
| `binary_insertion_sort` | O(n log n) comparisons, O(n^2) moves | O(n^2) | O(n^2) | True | Binary search reduces comparisons but not shifts. |
| `merge_sort` | O(n log n) | O(n log n) | O(n log n) | True | Stable divide-and-conquer baseline. |
| `iterative_merge_sort` | O(n log n) | O(n log n) | O(n log n) | True | Bottom-up merge sort. |
| `quick_sort` | O(n log n) | O(n log n) | O(n^2) | False | Educational out-of-place partitioning. |
| `randomized_quick_sort` | O(n log n) | O(n log n) | O(n^2) | False | Random pivot reduces structured bad cases probabilistically. |
| `three_way_quick_sort` | O(n log n) | O(n log n) | O(n^2) | False | Good when duplicates are common. |
| `heap_sort` | O(n log n) | O(n log n) | O(n log n) | False | Worst-case robust; this implementation uses heapq extra storage. |
| `shell_sort` | depends on gaps | roughly subquadratic | O(n^2) | False | Practical simple in-place method; exact bounds gap-dependent. |
| `counting_sort` | O(n + k) | O(n + k) | O(n + k) | True | Integers with small value range. |
| `radix_sort` | O(d(n+b)) | O(d(n+b)) | O(d(n+b)) | True | Integers; depends on digit count/base. |
| `bucket_sort` | O(n+k) | distribution-dependent | O(n^2) | True | Numeric values under suitable distribution assumptions. |
| `timsort` | O(n) | O(n log n) | O(n log n) | True | Python's production sorted/list.sort baseline. |
| `introsort` | O(n log n) | O(n log n) | O(n log n) | False | Quick sort with heap fallback and insertion cutoff. |
| `cocktail_shaker_sort` | O(n) | O(n^2) | O(n^2) | True | Bidirectional bubble sort. |
| `comb_sort` | O(n log n) empirical | subquadratic empirical | O(n^2) | False | Improves bubble sort by removing turtles. |
| `gnome_sort` | O(n) | O(n^2) | O(n^2) | True | Insertion-sort-like adjacent swaps. |
| `odd_even_sort` | O(n) | O(n^2) | O(n^2) | True | Parallel sorting-network analogue. |
| `cycle_sort` | O(n^2) | O(n^2) | O(n^2) | False | Minimizes writes. |
| `bitonic_sort` | O(log^2 n) depth | O(n log^2 n) work | O(n log^2 n) work | False | Useful in parallel/network settings; fallback for non-powers of two. |
| `pancake_sort` | O(n^2) | O(n^2) | O(n^2) | False | Constrained operation model. |
| `strand_sort` | O(n) | O(n^2) | O(n^2) | True | Good when long natural strands exist. |
| `tree_sort` | O(n log n) | O(n log n) | O(n^2) | False | Unbalanced BST; degrades on sorted input. |
| `tournament_sort` | O(n log n) | O(n log n) | O(n log n) | False | Heap-backed tournament implementation. |
| `adaptive_hybrid_sort` | input-dependent | input-dependent | O(n log n) except counting path O(n+k) | False | Heuristic combination of known techniques. |
| `entropy_aware_sort` | input-dependent | input-dependent | O(n log n) except integer paths | False | Entropy/range-driven strategy selection. |
| `run_detection_hybrid_sort` | O(n) | O(n log n) | O(n log n) | True | Simplified TimSort-like run detection. |
