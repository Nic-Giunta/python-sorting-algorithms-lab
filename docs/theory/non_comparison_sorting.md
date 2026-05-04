# Non-comparison sorting

Counting sort, radix sort, and bucket sort can beat the comparison lower bound because they use assumptions beyond pairwise comparisons.

- Counting Sort is `O(n + k)`, where `k` is the integer value range.
- Radix Sort is often written `O(d(n + b))`, where `d` is the number of digits and `b` is the base/bucket count.
- Bucket Sort can be near-linear under distribution assumptions, but can degrade when buckets become imbalanced.

These algorithms are not universally superior. Their memory use and preconditions matter. A small integer range is a materially different problem from arbitrary object sorting.
