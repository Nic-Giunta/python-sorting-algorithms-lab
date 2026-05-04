# TimSort

## Spiegazione teorica

TimSort belongs to the **hybrid** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(n)`, `O(n log n)`, and `O(n log n)` with `O(n)` auxiliary space in the model used by this repository.

## Idea intuitiva

Exploit real-world partial order by detecting monotone runs and merging them carefully.

## Pseudocodice

```text
detect natural runs; extend short runs; merge runs under invariants
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | O(n) |
| Average case | O(n log n) |
| Worst case | O(n log n) |
| Complessità spaziale | O(n) |
| Stabilità | stabile |
| In-place | no / usa memoria ausiliaria |
| Adattività | sì |

## Casi d'uso ideali

General Python object sorting; partially ordered real-world data.

## Casi in cui è sconsigliato

Rarely sconsigliato in Python; for small integer ranges, counting/radix may be asymptotically better under preconditions.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("timsort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

As a comparison-based method, it is subject to the Ω(n log n) lower bound in the general arbitrary-key model.
