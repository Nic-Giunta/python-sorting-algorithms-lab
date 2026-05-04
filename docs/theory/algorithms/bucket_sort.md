# Bucket Sort

## Spiegazione teorica

Bucket Sort belongs to the **distribution** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(n+k)`, `distribution-dependent`, and `O(n^2)` with `O(n+k)` auxiliary space in the model used by this repository.

## Idea intuitiva

Exploit an assumed distribution by grouping nearby numeric values into buckets before local sorting.

## Pseudocodice

```text
scatter numeric values into buckets; sort buckets; concatenate buckets
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | O(n+k) |
| Average case | distribution-dependent |
| Worst case | O(n^2) |
| Complessità spaziale | O(n+k) |
| Stabilità | stabile |
| In-place | no / usa memoria ausiliaria |
| Adattività | no |

## Casi d'uso ideali

Numeric data that is close to uniformly distributed.

## Casi in cui è sconsigliato

Highly skewed data without adaptive bucket control.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("bucket_sort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

It avoids the comparison lower bound only by using additional assumptions about keys/distribution; without those assumptions it is not a universal replacement.
