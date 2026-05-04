# Lower bounds

The central lower bound for general comparison sorting is `Ω(n log n)` in the worst case. The proof follows from the decision-tree argument: a correct sorter must distinguish all `n!` permutations, and each comparison gives at most one bit of branching information.

Consequences:

1. A claimed general-purpose comparison sort with guaranteed `O(n)` worst-case comparisons would contradict the model.
2. Linear-time behavior is possible for special input classes, such as already sorted data or bounded integer alphabets.
3. Benchmark wins do not invalidate lower bounds; they usually reflect constants, implementation details, input distributions, or preconditions.
