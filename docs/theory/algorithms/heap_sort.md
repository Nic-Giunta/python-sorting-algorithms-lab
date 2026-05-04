# Heap Sort

## Spiegazione teorica

Heap Sort belongs to the **selection/heap** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(n log n)`, `O(n log n)`, and `O(n log n)` with `O(n)` auxiliary space in the model used by this repository.

## Idea intuitiva

Represent the unsorted region as a heap so the next smallest/largest element can be selected in logarithmic time.

## Pseudocodice

```text
heapify input; repeatedly extract the minimum
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | O(n log n) |
| Average case | O(n log n) |
| Worst case | O(n log n) |
| Complessità spaziale | O(n) |
| Stabilità | non stabile |
| In-place | no / usa memoria ausiliaria |
| Adattività | no |

## Casi d'uso ideali

Worst-case O(n log n) sorting with selection-like behavior.

## Casi in cui è sconsigliato

When stability or cache-friendly sequential merging is required.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("heap_sort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

As a comparison-based method, it is subject to the Ω(n log n) lower bound in the general arbitrary-key model.
