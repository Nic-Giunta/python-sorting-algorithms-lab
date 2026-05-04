# Counting Sort

## Spiegazione teorica

Counting Sort belongs to the **non-comparison** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(n + k)`, `O(n + k)`, and `O(n + k)` with `O(n + k)` auxiliary space in the model used by this repository.

## Idea intuitiva

Replace comparisons with direct frequency counting over a finite integer range.

## Pseudocodice

```text
count integer frequencies over range k; emit values by cumulative order
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | O(n + k) |
| Average case | O(n + k) |
| Worst case | O(n + k) |
| Complessità spaziale | O(n + k) |
| Stabilità | stabile |
| In-place | no / usa memoria ausiliaria |
| Adattività | no |

## Casi d'uso ideali

Integers with small range k relative to n.

## Casi in cui è sconsigliato

Large sparse integer ranges or non-integer keys.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("counting_sort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

It avoids the comparison lower bound only by using additional assumptions about keys/distribution; without those assumptions it is not a universal replacement.
