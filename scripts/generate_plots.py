from __future__ import annotations

import argparse
from sorting_lab.benchmark.plotting import generate_all_plots

parser = argparse.ArgumentParser()
parser.add_argument("--input", default="benchmarks/results/raw/results.csv")
parser.add_argument("--output-dir", default="benchmarks/results/plots")
args = parser.parse_args()
for path in generate_all_plots(args.input, args.output_dir):
    print(path)
