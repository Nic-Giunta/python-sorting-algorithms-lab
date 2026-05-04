from __future__ import annotations

from pathlib import Path

for folder in ["benchmarks/results/raw", "benchmarks/results/tables", "benchmarks/results/plots"]:
    path = Path(folder)
    path.mkdir(parents=True, exist_ok=True)
    for child in path.iterdir():
        if child.is_file() and child.name != ".gitkeep":
            child.unlink()
