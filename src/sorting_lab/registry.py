"""Algorithm registry and metadata."""

from __future__ import annotations
from dataclasses import dataclass
from collections.abc import Callable, Sequence
from typing import Any, TypeVar

from sorting_lab.algorithms.bubble_sort import bubble_sort, optimized_bubble_sort
from sorting_lab.algorithms.selection_sort import selection_sort
from sorting_lab.algorithms.insertion_sort import insertion_sort
from sorting_lab.algorithms.binary_insertion_sort import binary_insertion_sort
from sorting_lab.algorithms.merge_sort import merge_sort, iterative_merge_sort
from sorting_lab.algorithms.quick_sort import quick_sort, randomized_quick_sort, three_way_quick_sort
from sorting_lab.algorithms.heap_sort import heap_sort
from sorting_lab.algorithms.shell_sort import shell_sort
from sorting_lab.algorithms.counting_sort import counting_sort
from sorting_lab.algorithms.radix_sort import radix_sort
from sorting_lab.algorithms.bucket_sort import bucket_sort
from sorting_lab.algorithms.timsort_wrapper import timsort
from sorting_lab.algorithms.introsort import introsort
from sorting_lab.algorithms.cocktail_shaker_sort import cocktail_shaker_sort
from sorting_lab.algorithms.comb_sort import comb_sort
from sorting_lab.algorithms.gnome_sort import gnome_sort
from sorting_lab.algorithms.odd_even_sort import odd_even_sort
from sorting_lab.algorithms.cycle_sort import cycle_sort
from sorting_lab.algorithms.bitonic_sort import bitonic_sort
from sorting_lab.algorithms.pancake_sort import pancake_sort
from sorting_lab.algorithms.strand_sort import strand_sort
from sorting_lab.algorithms.tree_sort import tree_sort
from sorting_lab.algorithms.tournament_sort import tournament_sort
from sorting_lab.algorithms.experimental.adaptive_hybrid_sort import adaptive_hybrid_sort
from sorting_lab.algorithms.experimental.entropy_aware_sort import entropy_aware_sort
from sorting_lab.algorithms.experimental.run_detection_hybrid_sort import run_detection_hybrid_sort
from sorting_lab.algorithms.experimental.runfusion_sort import runfusion_sort

T = TypeVar("T")
SortFunction = Callable[[Sequence[Any]], list[Any]]


@dataclass(frozen=True, slots=True)
class AlgorithmSpec:
    """Metadata describing an algorithm for docs and benchmarks."""

    name: str
    family: str
    best: str
    average: str
    worst: str
    space: str
    stable: bool
    in_place_internal: bool
    adaptive: bool
    comparison_based: bool
    notes: str


ALGORITHM_REGISTRY: dict[str, SortFunction] = {
    "bubble_sort": bubble_sort,
    "optimized_bubble_sort": optimized_bubble_sort,
    "selection_sort": selection_sort,
    "insertion_sort": insertion_sort,
    "binary_insertion_sort": binary_insertion_sort,
    "merge_sort": merge_sort,
    "iterative_merge_sort": iterative_merge_sort,
    "quick_sort": quick_sort,
    "randomized_quick_sort": randomized_quick_sort,
    "three_way_quick_sort": three_way_quick_sort,
    "heap_sort": heap_sort,
    "shell_sort": shell_sort,
    "counting_sort": counting_sort,
    "radix_sort": radix_sort,
    "bucket_sort": bucket_sort,
    "timsort": timsort,
    "introsort": introsort,
    "cocktail_shaker_sort": cocktail_shaker_sort,
    "comb_sort": comb_sort,
    "gnome_sort": gnome_sort,
    "odd_even_sort": odd_even_sort,
    "cycle_sort": cycle_sort,
    "bitonic_sort": bitonic_sort,
    "pancake_sort": pancake_sort,
    "strand_sort": strand_sort,
    "tree_sort": tree_sort,
    "tournament_sort": tournament_sort,
    "adaptive_hybrid_sort": adaptive_hybrid_sort,
    "entropy_aware_sort": entropy_aware_sort,
    "run_detection_hybrid_sort": run_detection_hybrid_sort,
    "runfusion_sort": runfusion_sort,
}

ALGORITHM_SPECS: dict[str, AlgorithmSpec] = {
    "bubble_sort": AlgorithmSpec("Bubble Sort", "exchange", "O(n)", "O(n^2)", "O(n^2)", "O(1)", True, True, False, True, "Educational; slow on large inputs."),
    "optimized_bubble_sort": AlgorithmSpec("Optimized Bubble Sort", "exchange", "O(n)", "O(n^2)", "O(n^2)", "O(1)", True, True, True, True, "Stops after a no-swap pass."),
    "selection_sort": AlgorithmSpec("Selection Sort", "selection", "O(n^2)", "O(n^2)", "O(n^2)", "O(1)", False, True, False, True, "Few swaps, many comparisons."),
    "insertion_sort": AlgorithmSpec("Insertion Sort", "insertion", "O(n)", "O(n^2)", "O(n^2)", "O(1)", True, True, True, True, "Strong on tiny or nearly sorted data."),
    "binary_insertion_sort": AlgorithmSpec("Binary Insertion Sort", "insertion", "O(n log n) comparisons, O(n^2) moves", "O(n^2)", "O(n^2)", "O(1)", True, True, True, True, "Binary search reduces comparisons but not shifts."),
    "merge_sort": AlgorithmSpec("Merge Sort", "merge", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", True, False, False, True, "Stable divide-and-conquer baseline."),
    "iterative_merge_sort": AlgorithmSpec("Iterative Merge Sort", "merge", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", True, False, False, True, "Bottom-up merge sort."),
    "quick_sort": AlgorithmSpec("Quick Sort", "partition", "O(n log n)", "O(n log n)", "O(n^2)", "O(n log n)", False, False, False, True, "Educational out-of-place partitioning."),
    "randomized_quick_sort": AlgorithmSpec("Randomized Quick Sort", "partition", "O(n log n)", "O(n log n)", "O(n^2)", "O(n log n)", False, False, False, True, "Random pivot reduces structured bad cases probabilistically."),
    "three_way_quick_sort": AlgorithmSpec("Three-Way Quick Sort", "partition", "O(n log n)", "O(n log n)", "O(n^2)", "O(n log n)", False, False, True, True, "Good when duplicates are common."),
    "heap_sort": AlgorithmSpec("Heap Sort", "selection/heap", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", False, False, False, True, "Worst-case robust; this implementation uses heapq extra storage."),
    "shell_sort": AlgorithmSpec("Shell Sort", "gap insertion", "depends on gaps", "roughly subquadratic", "O(n^2)", "O(1)", False, True, True, True, "Practical simple in-place method; exact bounds gap-dependent."),
    "counting_sort": AlgorithmSpec("Counting Sort", "non-comparison", "O(n + k)", "O(n + k)", "O(n + k)", "O(n + k)", True, False, False, False, "Integers with small value range."),
    "radix_sort": AlgorithmSpec("Radix Sort", "non-comparison", "O(d(n+b))", "O(d(n+b))", "O(d(n+b))", "O(n+b)", True, False, False, False, "Integers; depends on digit count/base."),
    "bucket_sort": AlgorithmSpec("Bucket Sort", "distribution", "O(n+k)", "distribution-dependent", "O(n^2)", "O(n+k)", True, False, False, False, "Numeric values under suitable distribution assumptions."),
    "timsort": AlgorithmSpec("TimSort", "hybrid", "O(n)", "O(n log n)", "O(n log n)", "O(n)", True, False, True, True, "Python's production sorted/list.sort baseline."),
    "introsort": AlgorithmSpec("IntroSort", "hybrid", "O(n log n)", "O(n log n)", "O(n log n)", "O(log n)", False, True, False, True, "Quick sort with heap fallback and insertion cutoff."),
    "cocktail_shaker_sort": AlgorithmSpec("Cocktail Shaker Sort", "exchange", "O(n)", "O(n^2)", "O(n^2)", "O(1)", True, True, True, True, "Bidirectional bubble sort."),
    "comb_sort": AlgorithmSpec("Comb Sort", "exchange", "O(n log n) empirical", "subquadratic empirical", "O(n^2)", "O(1)", False, True, True, True, "Improves bubble sort by removing turtles."),
    "gnome_sort": AlgorithmSpec("Gnome Sort", "exchange/insertion", "O(n)", "O(n^2)", "O(n^2)", "O(1)", True, True, True, True, "Insertion-sort-like adjacent swaps."),
    "odd_even_sort": AlgorithmSpec("Odd-Even Sort", "exchange/network", "O(n)", "O(n^2)", "O(n^2)", "O(1)", True, True, True, True, "Parallel sorting-network analogue."),
    "cycle_sort": AlgorithmSpec("Cycle Sort", "cycle", "O(n^2)", "O(n^2)", "O(n^2)", "O(1)", False, True, False, True, "Minimizes writes."),
    "bitonic_sort": AlgorithmSpec("Bitonic Sort", "sorting network", "O(log^2 n) depth", "O(n log^2 n) work", "O(n log^2 n) work", "O(log n)", False, True, False, True, "Useful in parallel/network settings; fallback for non-powers of two."),
    "pancake_sort": AlgorithmSpec("Pancake Sort", "prefix reversal", "O(n^2)", "O(n^2)", "O(n^2)", "O(1)", False, True, False, True, "Constrained operation model."),
    "strand_sort": AlgorithmSpec("Strand Sort", "merge", "O(n)", "O(n^2)", "O(n^2)", "O(n)", True, False, True, True, "Good when long natural strands exist."),
    "tree_sort": AlgorithmSpec("Tree Sort", "tree", "O(n log n)", "O(n log n)", "O(n^2)", "O(n)", False, False, False, True, "Unbalanced BST; degrades on sorted input."),
    "tournament_sort": AlgorithmSpec("Tournament Sort", "selection/tournament", "O(n log n)", "O(n log n)", "O(n log n)", "O(n)", False, False, False, True, "Heap-backed tournament implementation."),
    "adaptive_hybrid_sort": AlgorithmSpec("AdaptiveHybridSort", "experimental hybrid", "input-dependent", "input-dependent", "O(n log n) except counting path O(n+k)", "O(n+k)", False, False, True, True, "Heuristic combination of known techniques."),
    "entropy_aware_sort": AlgorithmSpec("EntropyAwareSort", "experimental hybrid", "input-dependent", "input-dependent", "O(n log n) except integer paths", "O(n+k)", False, False, True, False, "Entropy/range-driven strategy selection."),
    "run_detection_hybrid_sort": AlgorithmSpec("RunDetectionHybridSort", "experimental hybrid", "O(n)", "O(n log n)", "O(n log n)", "O(n)", True, False, True, True, "Simplified TimSort-like run detection."),
    "runfusion_sort": AlgorithmSpec("RunFusion Sort", "experimental hybrid", "O(n)", "O(n log n)", "O(n log n)", "O(n)", True, False, True, True, "Experimental stable run-fusion merge sort; research prototype, no superiority claim."),
}

COMPARISON_COUNT_COMPATIBLE = {
    name for name, spec in ALGORITHM_SPECS.items() if spec.comparison_based and name not in {"bucket_sort"}
}


def get_algorithm(name: str) -> SortFunction:
    """Return a sorting function by registry name."""
    try:
        return ALGORITHM_REGISTRY[name]
    except KeyError as exc:
        available = ", ".join(sorted(ALGORITHM_REGISTRY))
        raise ValueError(f"unknown algorithm {name!r}; available: {available}") from exc
