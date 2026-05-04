"""Dependency-light SVG plot generation from raw benchmark CSV files.

The project lists Matplotlib as an optional plotting dependency, but this module
uses plain SVG so plots can be generated even in restricted environments where
Matplotlib's font cache is unavailable or slow.
"""

from __future__ import annotations

import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path
from typing import Iterable

PALETTE = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b", "#e377c2", "#7f7f7f", "#bcbd22", "#17becf"]


def _read_rows(results_csv: str | Path) -> list[dict[str, str]]:
    with Path(results_csv).open(newline="", encoding="utf-8") as f:
        return [row for row in csv.DictReader(f) if row.get("status") == "ok"]


def _float(row: dict[str, str], key: str) -> float | None:
    try:
        value = row.get(key, "")
        if value in {"", "nan", "NaN", None}:
            return None
        return float(value)
    except ValueError:
        return None


def _top_algorithms(rows: list[dict[str, str]], limit: int = 10) -> list[str]:
    grouped: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        value = _float(row, "mean_seconds")
        if value is not None:
            grouped[row["algorithm"]].append(value)
    return [name for name, _ in sorted(((k, statistics.fmean(v)) for k, v in grouped.items()), key=lambda x: x[1])[:limit]]


def _svg_header(width: int, height: int, title: str) -> list[str]:
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{width/2:.1f}" y="24" text-anchor="middle" font-family="Arial" font-size="18" font-weight="bold">{title}</text>',
    ]


def _scale(value: float, src_min: float, src_max: float, dst_min: float, dst_max: float) -> float:
    if src_max == src_min:
        return (dst_min + dst_max) / 2
    return dst_min + (value - src_min) * (dst_max - dst_min) / (src_max - src_min)


def _write_svg(path: Path, lines: Iterable[str]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def _line_chart(series: dict[str, list[tuple[float, float]]], path: Path, title: str, x_label: str, y_label: str, log: bool = False) -> Path:
    width, height = 1000, 650
    margin_l, margin_r, margin_t, margin_b = 80, 220, 50, 80
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b
    points = [(x, y) for values in series.values() for x, y in values if y > 0]
    if not points:
        return _write_svg(path, _svg_header(width, height, title) + [f'<text x="{width/2}" y="{height/2}" text-anchor="middle" font-family="Arial">No data</text>', '</svg>'])
    if log:
        series = {k: [(math.log10(max(x, 1e-12)), math.log10(max(y, 1e-12))) for x, y in v if y > 0] for k, v in series.items()}
        points = [(x, y) for values in series.values() for x, y in values]
    xs = [x for x, _ in points]
    ys = [y for _, y in points]
    lines = _svg_header(width, height, title)
    lines += [
        f'<line x1="{margin_l}" y1="{height-margin_b}" x2="{width-margin_r}" y2="{height-margin_b}" stroke="black"/>',
        f'<line x1="{margin_l}" y1="{margin_t}" x2="{margin_l}" y2="{height-margin_b}" stroke="black"/>',
        f'<text x="{margin_l + plot_w/2}" y="{height-25}" text-anchor="middle" font-family="Arial" font-size="13">{x_label}</text>',
        f'<text x="20" y="{margin_t + plot_h/2}" transform="rotate(-90 20 {margin_t + plot_h/2})" text-anchor="middle" font-family="Arial" font-size="13">{y_label}</text>',
    ]
    for idx, (name, values) in enumerate(series.items()):
        color = PALETTE[idx % len(PALETTE)]
        coords = []
        for x, y in sorted(values):
            px = _scale(x, min(xs), max(xs), margin_l, margin_l + plot_w)
            py = _scale(y, min(ys), max(ys), height - margin_b, margin_t)
            coords.append((px, py))
        if len(coords) >= 2:
            path_data = " ".join(f"{x:.1f},{y:.1f}" for x, y in coords)
            lines.append(f'<polyline points="{path_data}" fill="none" stroke="{color}" stroke-width="2"/>')
        for x, y in coords:
            lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{color}"/>')
        legend_y = margin_t + 20 + idx * 20
        lines.append(f'<rect x="{width-margin_r+20}" y="{legend_y-10}" width="12" height="12" fill="{color}"/>')
        lines.append(f'<text x="{width-margin_r+38}" y="{legend_y}" font-family="Arial" font-size="12">{name}</text>')
    lines.append('</svg>')
    return _write_svg(path, lines)


def plot_time_vs_size(results_csv: str | Path, output_dir: str | Path) -> Path:
    rows = _read_rows(results_csv)
    top = set(_top_algorithms(rows, 10))
    grouped: dict[tuple[str, int], list[float]] = defaultdict(list)
    for row in rows:
        if row["algorithm"] in top:
            grouped[(row["algorithm"], int(row["n"]))].append(float(row["mean_seconds"]))
    series: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for (algorithm, n), values in grouped.items():
        series[algorithm].append((n, statistics.fmean(values)))
    return _line_chart(series, Path(output_dir) / "time_vs_size.svg", "Runtime vs input size", "Input size n", "Mean seconds")


def plot_loglog_growth(results_csv: str | Path, output_dir: str | Path) -> Path:
    rows = _read_rows(results_csv)
    top = set(_top_algorithms(rows, 10))
    grouped: dict[tuple[str, int], list[float]] = defaultdict(list)
    for row in rows:
        if row["algorithm"] in top:
            grouped[(row["algorithm"], int(row["n"]))].append(float(row["mean_seconds"]))
    series: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for (algorithm, n), values in grouped.items():
        series[algorithm].append((n, statistics.fmean(values)))
    return _line_chart(series, Path(output_dir) / "loglog_growth.svg", "Log-log empirical growth", "log10(n)", "log10(mean seconds)", log=True)


def plot_comparisons_vs_size(results_csv: str | Path, output_dir: str | Path) -> Path:
    rows = _read_rows(results_csv)
    top = set(_top_algorithms(rows, 10))
    grouped: dict[tuple[str, int], list[float]] = defaultdict(list)
    for row in rows:
        value = _float(row, "comparisons")
        if row["algorithm"] in top and value is not None:
            grouped[(row["algorithm"], int(row["n"]))].append(value)
    series: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for (algorithm, n), values in grouped.items():
        series[algorithm].append((n, statistics.fmean(values)))
    return _line_chart(series, Path(output_dir) / "comparisons_vs_size.svg", "Comparisons vs input size", "Input size n", "Estimated comparisons")


def plot_memory_vs_size(results_csv: str | Path, output_dir: str | Path) -> Path:
    rows = _read_rows(results_csv)
    top = set(_top_algorithms(rows, 10))
    grouped: dict[tuple[str, int], list[float]] = defaultdict(list)
    for row in rows:
        value = _float(row, "peak_memory_bytes")
        if row["algorithm"] in top and value is not None:
            grouped[(row["algorithm"], int(row["n"]))].append(value)
    series: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for (algorithm, n), values in grouped.items():
        series[algorithm].append((n, statistics.fmean(values)))
    return _line_chart(series, Path(output_dir) / "memory_vs_size.svg", "Peak memory vs input size", "Input size n", "Peak traced bytes")


def plot_heatmap(results_csv: str | Path, output_dir: str | Path) -> Path:
    rows = _read_rows(results_csv)
    top = _top_algorithms(rows, 15)
    datasets = sorted({row["dataset"] for row in rows})
    values: dict[tuple[str, str], list[float]] = defaultdict(list)
    for row in rows:
        if row["algorithm"] in top:
            values[(row["algorithm"], row["dataset"])].append(float(row["mean_seconds"]))
    means = {k: statistics.fmean(v) for k, v in values.items()}
    max_v = max(means.values()) if means else 1.0
    width, height = 1200, 760
    cell_w, cell_h = 70, 28
    left, top_margin = 220, 70
    lines = _svg_header(width, height, "Algorithm/dataset runtime heatmap")
    for i, alg in enumerate(top):
        y = top_margin + i * cell_h
        lines.append(f'<text x="210" y="{y+18}" text-anchor="end" font-family="Arial" font-size="11">{alg}</text>')
        for j, dataset in enumerate(datasets):
            x = left + j * cell_w
            v = means.get((alg, dataset), 0.0)
            intensity = int(255 - 200 * (v / max_v)) if max_v else 255
            color = f'rgb(255,{intensity},{intensity})'
            lines.append(f'<rect x="{x}" y="{y}" width="{cell_w-2}" height="{cell_h-2}" fill="{color}" stroke="white"/>')
    for j, dataset in enumerate(datasets):
        x = left + j * cell_w + 12
        lines.append(f'<text x="{x}" y="{top_margin + len(top)*cell_h + 15}" transform="rotate(45 {x} {top_margin + len(top)*cell_h + 15})" font-family="Arial" font-size="10">{dataset}</text>')
    lines.append('</svg>')
    return _write_svg(Path(output_dir) / "heatmap_algorithm_dataset.svg", lines)


def plot_ranking(results_csv: str | Path, output_dir: str | Path) -> Path:
    rows = _read_rows(results_csv)
    grouped: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        grouped[row["algorithm"]].append(float(row["mean_seconds"]))
    ranking = sorted(((k, statistics.fmean(v)) for k, v in grouped.items()), key=lambda x: x[1])[:15]
    width, height = 950, 620
    left, top_m, bar_h = 260, 55, 28
    max_v = max((v for _, v in ranking), default=1.0)
    lines = _svg_header(width, height, "Average ranking: lower is better")
    for i, (name, value) in enumerate(ranking):
        y = top_m + i * (bar_h + 6)
        w = _scale(value, 0, max_v, 0, width - left - 80)
        lines.append(f'<text x="250" y="{y+18}" text-anchor="end" font-family="Arial" font-size="12">{i+1}. {name}</text>')
        lines.append(f'<rect x="{left}" y="{y}" width="{w:.1f}" height="{bar_h}" fill="#1f77b4"/>')
        lines.append(f'<text x="{left+w+6:.1f}" y="{y+18}" font-family="Arial" font-size="11">{value:.6f}s</text>')
    lines.append('</svg>')
    return _write_svg(Path(output_dir) / "average_ranking.svg", lines)


def plot_boxplot_times(results_csv: str | Path, output_dir: str | Path) -> Path:
    rows = _read_rows(results_csv)
    top = _top_algorithms(rows, 10)
    grouped: dict[str, list[float]] = defaultdict(list)
    for row in rows:
        if row["algorithm"] in top:
            grouped[row["algorithm"]].append(float(row["mean_seconds"]))
    all_values = [v for vals in grouped.values() for v in vals]
    width, height = 1000, 600
    left, right, top_m = 250, 60, 60
    max_v = max(all_values) if all_values else 1.0
    lines = _svg_header(width, height, "Runtime dispersion by algorithm")
    for i, alg in enumerate(top):
        vals = sorted(grouped[alg])
        if not vals:
            continue
        q1 = statistics.quantiles(vals, n=4, method="inclusive")[0]
        med = statistics.median(vals)
        q3 = statistics.quantiles(vals, n=4, method="inclusive")[2]
        lo, hi = vals[0], vals[-1]
        y = top_m + i * 45
        x_lo = _scale(lo, 0, max_v, left, width-right)
        x_q1 = _scale(q1, 0, max_v, left, width-right)
        x_med = _scale(med, 0, max_v, left, width-right)
        x_q3 = _scale(q3, 0, max_v, left, width-right)
        x_hi = _scale(hi, 0, max_v, left, width-right)
        lines.append(f'<text x="240" y="{y+6}" text-anchor="end" font-family="Arial" font-size="12">{alg}</text>')
        lines.append(f'<line x1="{x_lo:.1f}" y1="{y}" x2="{x_hi:.1f}" y2="{y}" stroke="black"/>')
        lines.append(f'<rect x="{x_q1:.1f}" y="{y-10}" width="{max(1, x_q3-x_q1):.1f}" height="20" fill="#aec7e8" stroke="black"/>')
        lines.append(f'<line x1="{x_med:.1f}" y1="{y-12}" x2="{x_med:.1f}" y2="{y+12}" stroke="black" stroke-width="2"/>')
    lines.append('</svg>')
    return _write_svg(Path(output_dir) / "boxplot_times.svg", lines)


def generate_all_plots(results_csv: str | Path, output_dir: str | Path) -> list[Path]:
    """Generate all standard benchmark SVG plots."""
    return [
        plot_time_vs_size(results_csv, output_dir),
        plot_comparisons_vs_size(results_csv, output_dir),
        plot_memory_vs_size(results_csv, output_dir),
        plot_heatmap(results_csv, output_dir),
        plot_ranking(results_csv, output_dir),
        plot_loglog_growth(results_csv, output_dir),
        plot_boxplot_times(results_csv, output_dir),
    ]
