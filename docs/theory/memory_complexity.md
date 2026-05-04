# Memory complexity

Memory complexity includes auxiliary arrays, recursion stacks, buckets, counters, and implementation-specific temporary lists. For example, merge sort uses O(n) auxiliary memory, heap sort can be in-place theoretically but this repository's heap-backed version uses an auxiliary heap copy, and counting sort uses O(n + k) output/counter memory.

The benchmark records Python `tracemalloc` peak memory as an implementation metric. This should not be confused with language-independent asymptotic space bounds.
