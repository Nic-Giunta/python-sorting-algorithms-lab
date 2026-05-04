# Benchmark methodology

Benchmarks are intentionally reproducible and conservative.

- Dataset generation is separated from timed sorting calls.
- Seeds are fixed and listed in the YAML configuration.
- Multiple repetitions are used for each algorithm/dataset/size cell.
- Raw results are saved to CSV before plots or summary tables are generated.
- Very slow quadratic algorithms are guarded for large `n` to avoid benchmark runs that provide little signal.
- Correctness is checked against Python `sorted()` after each timed run.

The initial configuration is small enough for continuous integration and broad algorithm coverage. It is not sufficient for academic claims. Larger runs should be executed on pinned hardware with CPU governor, thermal, and background-load controls documented.
