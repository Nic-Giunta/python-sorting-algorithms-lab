# Research notes: experimental algorithms

## AdaptiveHybridSort

**Classification:** hybrid heuristic/variant, not a fundamentally new sorting model.

The algorithm samples adjacent inversions, checks integer range size, estimates duplicate density, and dispatches to insertion/run-aware, counting, three-way quicksort, IntroSort, or merge sort. Its promise is robustness through guarded specialization. Its risk is diagnostic overhead and brittle thresholds.

## EntropyAwareSort

**Classification:** distribution-aware hybrid heuristic.

The algorithm estimates frequency entropy and integer range. Low entropy suggests many duplicates and favors three-way partitioning; small integer range favors Counting Sort; non-negative bounded integers may favor Radix Sort; otherwise it uses IntroSort. It is not universally comparison-based because some paths use non-comparison sorting under explicit preconditions.

## RunDetectionHybridSort

**Classification:** simplified TimSort-inspired variant.

The algorithm detects ascending and descending runs, reverses descending runs, extends short runs with insertion sort, and merges stably. It is the most theoretically conservative experimental candidate because its structure aligns with known adaptive stable mergesort ideas.

## Limitations and scientific honesty

None of these algorithms should be described as "the best" without much stronger evidence. They combine known techniques; any novelty claim would need a literature review, formal proof, and robust empirical validation against strong industrial baselines such as TimSort, pdqsort-style partitioning where applicable, and optimized radix implementations for integer workloads.
