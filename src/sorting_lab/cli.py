"""Command-line interface for Sorting Lab."""

from __future__ import annotations
import argparse
import csv
from pathlib import Path

from sorting_lab.benchmark.runner import run_benchmarks, summarize_to_markdown
from sorting_lab.benchmark.plotting import generate_all_plots
from sorting_lab.registry import ALGORITHM_REGISTRY, get_algorithm
from sorting_lab.utils.data_generation import DATASET_FACTORIES, generate_dataset
from sorting_lab.utils.validation import parse_numeric_csv


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(prog="sorting-lab", description="Sorting algorithm laboratory")
    sub = parser.add_subparsers(dest="command", required=True)

    sort = sub.add_parser("sort", help="sort a comma-separated list")
    sort.add_argument("--algorithm", required=True, choices=sorted(ALGORITHM_REGISTRY))
    sort.add_argument("--data", required=True, help='example: "5,3,1,4,2"')

    gen = sub.add_parser("generate", help="generate a benchmark dataset")
    gen.add_argument("--dataset", required=True, choices=sorted(DATASET_FACTORIES))
    gen.add_argument("--n", type=int, required=True)
    gen.add_argument("--seed", type=int, default=42)
    gen.add_argument("--output", type=Path)

    bench = sub.add_parser("benchmark", help="run benchmarks")
    bench.add_argument("--config", type=Path, default=Path("benchmarks/configs/benchmark_config.yaml"))

    plot = sub.add_parser("plot", help="generate plots from raw CSV")
    plot.add_argument("--input", type=Path, required=True)
    plot.add_argument("--output-dir", type=Path, default=Path("benchmarks/results/plots"))

    export = sub.add_parser("export", help="export Markdown summary from CSV")
    export.add_argument("--input", type=Path, required=True)
    export.add_argument("--output", type=Path, default=Path("benchmarks/results/tables/summary.md"))
    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""
    args = build_parser().parse_args(argv)
    if args.command == "sort":
        values = parse_numeric_csv(args.data)
        print(get_algorithm(args.algorithm)(values))
        return 0
    if args.command == "generate":
        values = generate_dataset(args.dataset, args.n, args.seed)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            with args.output.open("w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["value"])
                writer.writerows([[x] for x in values])
        else:
            print(values)
        return 0
    if args.command == "benchmark":
        path = run_benchmarks(args.config)
        print(path)
        return 0
    if args.command == "plot":
        paths = generate_all_plots(args.input, args.output_dir)
        for path in paths:
            print(path)
        return 0
    if args.command == "export":
        print(summarize_to_markdown(args.input, args.output))
        return 0
    raise AssertionError("unreachable")


if __name__ == "__main__":
    raise SystemExit(main())
