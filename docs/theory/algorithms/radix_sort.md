# Radix Sort

## Spiegazione teorica

Radix Sort belongs to the **non-comparison** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(d(n+b))`, `O(d(n+b))`, and `O(d(n+b))` with `O(n+b)` auxiliary space in the model used by this repository.

## Idea intuitiva

Exploit digit representation and stable passes so local digit ordering composes into full numeric ordering.

## Pseudocodice

```text
stable-sort integers digit by digit from least significant to most significant
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | O(d(n+b)) |
| Average case | O(d(n+b)) |
| Worst case | O(d(n+b)) |
| Complessità spaziale | O(n+b) |
| Stabilità | stabile |
| In-place | no / usa memoria ausiliaria |
| Adattività | no |

## Casi d'uso ideali

Integer keys with bounded digit length.

## Casi in cui è sconsigliato

Arbitrary objects or keys without fixed digit representation.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("radix_sort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

It avoids the comparison lower bound only by using additional assumptions about keys/distribution; without those assumptions it is not a universal replacement.
