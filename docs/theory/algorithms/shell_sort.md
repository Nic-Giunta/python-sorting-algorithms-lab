# Shell Sort

## Spiegazione teorica

Shell Sort belongs to the **gap insertion** family. Its key theoretical properties are summarized by best/average/worst time bounds of `depends on gaps`, `roughly subquadratic`, and `O(n^2)` with `O(1)` auxiliary space in the model used by this repository.

## Idea intuitiva

Allow distant elements to move earlier using large gaps, then refine with smaller gaps until ordinary insertion sort finishes.

## Pseudocodice

```text
perform insertion sort over decreasing gap sequences until gap is one
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | depends on gaps |
| Average case | roughly subquadratic |
| Worst case | O(n^2) |
| Complessità spaziale | O(1) |
| Stabilità | non stabile |
| In-place | sì a livello interno |
| Adattività | sì |

## Casi d'uso ideali

Simple in-place sorting for moderate arrays where a practical gap sequence is acceptable.

## Casi in cui è sconsigliato

When a precise tight worst-case bound for a specific gap sequence is required.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("shell_sort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

As a comparison-based method, it is subject to the Ω(n log n) lower bound in the general arbitrary-key model.
