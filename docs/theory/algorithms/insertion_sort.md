# Insertion Sort

## Spiegazione teorica

Insertion Sort belongs to the **insertion** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(n)`, `O(n^2)`, and `O(n^2)` with `O(1)` auxiliary space in the model used by this repository.

## Idea intuitiva

Like sorting playing cards: keep a sorted prefix and insert the next card into its proper position.

## Pseudocodice

```text
scan left to right; insert current item into the already sorted prefix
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
| Adattività | sì |

## Casi d'uso ideali

Tiny arrays, nearly sorted arrays, and as a base case inside hybrids.

## Casi in cui è sconsigliato

Large randomly ordered arrays.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("insertion_sort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

As a comparison-based method, it is subject to the Ω(n log n) lower bound in the general arbitrary-key model.
