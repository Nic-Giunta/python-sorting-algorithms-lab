# Merge Sort

## Spiegazione teorica

Merge Sort belongs to the **merge** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(n log n)`, `O(n log n)`, and `O(n log n)` with `O(n)` auxiliary space in the model used by this repository.

## Idea intuitiva

Divide the list into smaller lists, sort them independently, then merge sorted results without breaking equal-key order.

## Pseudocodice

```text
recursively split; sort halves; merge two sorted halves stably
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | O(n log n) |
| Average case | O(n log n) |
| Worst case | O(n log n) |
| Complessità spaziale | O(n) |
| Stabilità | stabile |
| In-place | no / usa memoria ausiliaria |
| Adattività | no |

## Casi d'uso ideali

Stable sorting with predictable O(n log n) time.

## Casi in cui è sconsigliato

Memory-constrained settings where O(n) auxiliary storage is unacceptable.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("merge_sort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

As a comparison-based method, it is subject to the Ω(n log n) lower bound in the general arbitrary-key model.
