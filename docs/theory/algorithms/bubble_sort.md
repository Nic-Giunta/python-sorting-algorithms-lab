# Bubble Sort

## Spiegazione teorica

Bubble Sort belongs to the **exchange** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(n)`, `O(n^2)`, and `O(n^2)` with `O(1)` auxiliary space in the model used by this repository.

## Idea intuitiva

Large elements "bubble" toward the end through local adjacent swaps. It is easy to reason about but usually inefficient.

## Pseudocodice

```text
repeat passes over adjacent pairs; swap when out of order; optionally stop after no-swap pass
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | O(n) |
| Average case | O(n^2) |
| Worst case | O(n^2) |
| Complessità spaziale | O(1) |
| Stabilità | stabile |
| In-place | sì a livello interno |
| Adattività | no |

## Casi d'uso ideali

Teaching adjacent-swap invariants; tiny inputs only.

## Casi in cui è sconsigliato

Large datasets; random data; performance-critical code.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("bubble_sort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

As a comparison-based method, it is subject to the Ω(n log n) lower bound in the general arbitrary-key model.
