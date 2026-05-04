from __future__ import annotations

from sorting_lab.benchmark.runner import run_benchmarks, summarize_to_markdown
from sorting_lab.benchmark.plotting import generate_all_plots

if __name__ == "__main__":
    csv_path = run_benchmarks("benchmarks/configs/benchmark_config.yaml")
    summarize_to_markdown(csv_path, "benchmarks/results/tables/summary.md")
    for path in generate_all_plots(csv_path, "benchmarks/results/plots"):
        print(path)
