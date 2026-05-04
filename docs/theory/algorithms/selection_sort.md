# Selection Sort

## Spiegazione teorica

Selection Sort belongs to the **selection** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(n^2)`, `O(n^2)`, and `O(n^2)` with `O(1)` auxiliary space in the model used by this repository.

## Idea intuitiva

The sorted prefix grows by selecting the smallest remaining element. It minimizes writes relative to many exchange sorts.

## Pseudocodice

```text
for each position i, find minimum in suffix i..n-1 and swap it into i
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | O(n^2) |
| Average case | O(n^2) |
| Worst case | O(n^2) |
| Complessità spaziale | O(1) |
| Stabilità | non stabile |
| In-place | sì a livello interno |
| Adattività | no |

## Casi d'uso ideali

Situations where writes are much more expensive than comparisons and n is small.

## Casi in cui è sconsigliato

Large datasets where O(n²) comparisons dominate.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("selection_sort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

As a comparison-based method, it is subject to the Ω(n log n) lower bound in the general arbitrary-key model.
