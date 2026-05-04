# Comparison-based sorting

Comparison-based algorithms include insertion sort, merge sort, quick sort, heap sort, TimSort, IntroSort, and several educational exchange sorts. Their decision process can be modeled as a decision tree whose leaves represent possible input permutations.

For arbitrary distinct elements, the tree needs at least `n!` leaves. A binary decision tree of height `h` has at most `2^h` leaves, so `2^h >= n!` and therefore `h >= log2(n!) = Ω(n log n)`. This lower bound applies to the worst case and shows why no general comparison-based sorter can guarantee `o(n log n)` comparisons.

This does not prevent linear best cases on restricted inputs. Stable adaptive algorithms can exploit runs or nearly sorted structure, but their general worst-case comparison lower bound remains `Ω(n log n)`.
