# RunFusion Sort

RunFusion Sort is an experimental stable sorting line for this repository. The
current implementation is a conservative v0: a natural merge sort with
TimSort-inspired run detection, short-run insertion extension, and a balanced
adjacent merge schedule. It is a research prototype, not a claim of superiority
over Python's TimSort.

## Project Vision

The goal is to create a small, auditable platform for studying run-aware stable
sorting strategies in Python. RunFusion is intended to evolve through measured
experiments, with correctness and stability treated as non-negotiable
constraints.

The long-term research direction is to combine:

- natural run detection;
- a merge policy inspired by Powersort;
- adaptive galloping;
- duplicate-aware stable merging;
- optional numeric fast paths;
- cache-aware merge buffers;
- internal metrics for scientific reporting.

Each addition must be justified by tests, documented invariants, and
reproducible benchmarks before it becomes part of the public story.

## Technical Background

Natural merge sorts exploit existing monotone structure in the input. If an
array already contains long sorted runs, the algorithm can detect those runs and
merge them instead of treating every element as an isolated unit.

TimSort is the best-known production design in this family. It detects natural
runs, reverses strictly descending runs, extends short runs, and maintains a
carefully engineered stack of pending runs. CPython's `sorted()` and
`list.sort()` use a mature TimSort implementation in C.

Powersort is a newer merge-policy idea for natural merge sorting. It assigns a
power to merge nodes so the merge tree approximates an efficient nearly optimal
binary merge tree for the observed run partition.

RunFusion v0 does not implement Powersort. It implements only the safe base
needed to study future merge policies.

## TimSort, Powersort, and RunFusion

TimSort:

- Production algorithm with strong engineering history.
- Detects and normalizes natural runs.
- Extends short runs.
- Uses stack invariants and galloping optimizations.
- Is the primary baseline, not a strawman.

Powersort:

- Focuses on merge-policy quality for natural merge sort.
- Uses node powers to decide when adjacent runs should be merged.
- Requires a precise implementation and proof obligations.

RunFusion v0:

- Detects ascending and strictly descending runs.
- Reverses descending runs in the copied working array.
- Extends short runs with stable insertion sort.
- Merges adjacent runs in balanced levels.
- Keeps the public API compatible with the repository registry.
- Does not claim optimal merge scheduling.

## Implemented in v0

The file `src/sorting_lab/algorithms/experimental/runfusion_sort.py` implements:

- `runfusion_sort(data, *, min_run=None)`;
- `compute_minrun(n)`;
- `_detect_runs(arr)`;
- `_extend_short_runs(arr, runs, min_run)`;
- `_stable_merge(left, right)`;
- `_merge_runs_power_like(runs)`;
- the `Run(start, end, descending=False)` dataclass.

The v0 properties are:

- stable;
- comparison-based;
- returns a new list;
- does not mutate the input sequence;
- detects ascending and descending runs;
- reverses descending runs only when they are strictly descending;
- extends short runs by stable insertion sort;
- merges with left-run priority for equivalent elements;
- handles already sorted input in linear time after copying;
- has merge-sort-style `O(n log n)` worst-case behavior under the default
  bounded minrun policy.

## Research Hypotheses

The following are hypotheses or future experiments, not implemented facts:

- A true Powersort-style merge policy may reduce merge imbalance on irregular
  natural-run partitions.
- Galloping may improve repeated winner patterns during merge, but the trigger
  thresholds must be measured.
- Duplicate-aware merging may help `all_equal`, `few_distinct`, and
  `mostly_equal_with_noise` datasets without weakening stability.
- Numeric fast paths may help integer-only workloads, but they must not replace
  Python `sorted()` as the baseline and must remain stable when exposed through
  RunFusion.
- Cache-aware buffer reuse may reduce allocation pressure for large inputs.

## Pseudocode

```text
function runfusion_sort(data):
    arr = list(data)
    n = len(arr)
    if n <= 1:
        return arr

    min_run = compute_minrun(n)
    runs = detect_runs(arr)

    if len(runs) == 1:
        return arr

    runs = extend_short_runs(arr, runs, min_run)
    materialized = [arr[run.start:run.end] for run in runs]

    return merge_runs_power_like(materialized)

function stable_merge(left, right):
    i = 0
    j = 0
    out = []
    while i < len(left) and j < len(right):
        if right[j] < left[i]:
            append right[j]
            j += 1
        else:
            append left[i]
            i += 1
    append remaining left
    append remaining right
    return out
```

## Correctness Invariants

Input isolation:

- The public function begins with `arr = list(data)`.
- All run reversal and insertion extension happen only inside `arr`.

Run partition:

- Detected runs are represented as half-open intervals `[start, end)`.
- The detected runs cover the working array from left to right.
- After extension, returned runs are adjacent, non-overlapping intervals.

Run sortedness:

- Ascending runs are non-descending by construction.
- Descending runs are strictly descending before reversal and ascending after
  reversal.
- Short extended windows are sorted with stable insertion sort.

Merge correctness:

- Each materialized run is sorted.
- `_stable_merge` merges two sorted runs into one sorted run.
- `_merge_runs_power_like` only merges adjacent run groups, so global order
  semantics match natural merge sort.

Termination:

- Run detection advances at least one element per loop.
- Extension advances `position` to a larger `end`.
- Each merge level reduces the number of pending runs unless there is only one.

## Stability

RunFusion v0 preserves stability through three choices:

- Descending detection uses strict `<`, so equal elements are not placed inside
  the same reversed descending run.
- Insertion extension moves an element left only while `key < arr[j]`; equivalent
  elements are not shifted past each other.
- Stable merge takes from the right run only when `right[j] < left[i]`; otherwise
  it takes from the left run. This preserves equal-key order and supports objects
  that implement only `__lt__`.

## Complexity

With the default `compute_minrun` policy:

- Best case: `O(n)` comparisons after copying on already sorted input.
- Reverse sorted input: `O(n)` after copying because one strict descending run is
  reversed and returned.
- Average case: `O(n log n)` merge-sort-style behavior.
- Worst case: `O(n log n)` for bounded minrun extension plus stable merging.
- Auxiliary space: `O(n)`.

If callers pass a very large custom `min_run`, insertion extension can dominate.
The public metadata describes the default bounded policy.

## Benchmark Plan

The benchmark plan should compare RunFusion against:

- Python TimSort through `timsort`;
- `merge_sort` and `iterative_merge_sort`;
- `run_detection_hybrid_sort`;
- other experimental hybrids;
- integer-specific algorithms only on applicable integer datasets.

Dataset families should include:

- random uniform;
- already sorted;
- reverse sorted;
- nearly sorted;
- long runs;
- short runs;
- irregular runs;
- organ pipe;
- sawtooth;
- all equal;
- mostly equal with noise;
- few distinct;
- adversarial runs.

Required reporting:

- raw CSV generated by the benchmark runner;
- exact config file;
- Python version;
- hardware notes when running large experiments;
- no performance claims beyond the measured config.

The default repository config remains a smoke benchmark. Larger studies should
use `benchmarks/configs/runfusion_research_config.yaml` or a pinned derivative.

## Roadmap v0-v7

v0:

- Stable natural run detection.
- Short-run insertion extension.
- Balanced adjacent merge levels.
- Registry, tests, datasets, and documentation.

v1:

- Add internal metrics collection as an opt-in separate API.
- Track run count, detected descending runs, merge count, and max stack depth.

v2:

- Replace the level merge schedule with a real stack policy experiment.
- Preserve adjacency and document the invariant precisely.

v3:

- Implement true Powersort-style node powers.
- Add tests that validate merge order on known run partitions.

v4:

- Add adaptive galloping behind a conservative threshold.
- Benchmark repeated-winner merge patterns and random data regressions.

v5:

- Explore duplicate-aware merge paths while preserving left-run stability.
- Stress-test custom objects and `__lt__`-only records.

v6:

- Add optional numeric fast paths only if they remain stable and do not replace
  `sorted()` as the baseline.

v7:

- Evaluate cache-aware buffer reuse and large-run memory behavior.
- Publish full benchmark methodology and failure cases.

## Technical Risks and Mitigations

Risk: Reversing descending runs can break stability.

Mitigation: Detect only strictly descending runs; equal adjacent elements are not
reversed.

Risk: A merge policy can accidentally merge non-adjacent runs.

Mitigation: v0 merges only adjacent groups in left-to-right levels.

Risk: A numeric fast path could become unstable.

Mitigation: Keep numeric fast paths out of v0 and require dedicated stability
tests before adding them.

Risk: Benchmarks may overfit to friendly datasets.

Mitigation: Include random, duplicate-heavy, nearly sorted, reverse, sawtooth,
organ-pipe, and adversarial run datasets.

Risk: Documentation may overstate novelty.

Mitigation: Label implemented facts, research hypotheses, and unproven claims
separately.

## Success and Failure Criteria

Success criteria:

- Correctness matches `sorted(data)` across the test and benchmark inputs.
- Stability holds for equal-key custom objects.
- The algorithm does not mutate input sequences.
- Benchmark configs are reproducible and include strong baselines.
- Any future performance claim is scoped to a concrete benchmark config.

Failure criteria:

- Any instability on equal-key records.
- Any input mutation through the public API.
- Any undocumented merge-order change.
- Any claim that RunFusion is faster than TimSort without reproducible evidence.
- Any optimization that improves one dataset while silently breaking another
  correctness class.

## Research Questions

- Which run partitions make balanced level merging insufficient?
- Does a true Powersort policy reduce comparisons or wall time in Python, where
  interpreter overhead matters?
- Can galloping help Python-level merges enough to offset branch and bookkeeping
  overhead?
- Are duplicate-aware paths useful when Python object comparison is expensive?
- What metrics best predict whether run-aware sorting will outperform a plain
  merge sort implementation?
- Which adversarial run shapes should be included in the permanent benchmark
  suite?

## Possible Alternative Names

- NaturalFusion Sort
- RunMergeX
- FusionRuns
- PowerRun Merge
- StableRun Fusion
- RunWeave Sort

These names are placeholders. The implementation should earn a name through
clarity and evidence, not branding.
