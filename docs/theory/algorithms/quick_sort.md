# Quick Sort

## Spiegazione teorica

Quick Sort belongs to the **partition** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(n log n)`, `O(n log n)`, and `O(n^2)` with `O(n log n)` auxiliary space in the model used by this repository.

## Idea intuitiva

Use a pivot to divide the problem into smaller independent subproblems. Performance depends on partition balance.

## Pseudocodice

```text
choose pivot; partition into less/equal/greater; recursively sort partitions
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | O(n log n) |
| Average case | O(n log n) |
| Worst case | O(n^2) |
| Complessità spaziale | O(n log n) |
| Stabilità | non stabile |
| In-place | no / usa memoria ausiliaria |
| Adattività | no |

## Casi d'uso ideali

General in-memory sorting when good pivots and low overhead are available.

## Casi in cui è sconsigliato

Adversarial inputs without pivot safeguards; use IntroSort/TimSort for robust baselines.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("quick_sort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

As a comparison-based method, it is subject to the Ω(n log n) lower bound in the general arbitrary-key model.
