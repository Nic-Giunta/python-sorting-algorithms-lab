from __future__ import annotations

from pathlib import Path
from sorting_lab.registry import ALGORITHM_SPECS

out = Path("docs/theory/algorithm_summary.md")
out.parent.mkdir(parents=True, exist_ok=True)
lines = ["# Algorithm summary", "", "| Algorithm | Best | Average | Worst | Stable | Notes |", "|---|---:|---:|---:|---:|---|"]
for key, spec in ALGORITHM_SPECS.items():
    lines.append(f"| `{key}` | {spec.best} | {spec.average} | {spec.worst} | {spec.stable} | {spec.notes} |")
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(out)
