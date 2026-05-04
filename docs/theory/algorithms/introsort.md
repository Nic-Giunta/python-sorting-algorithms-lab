# IntroSort

## Spiegazione teorica

IntroSort belongs to the **hybrid** family. Its key theoretical properties are summarized by best/average/worst time bounds of `O(n log n)`, `O(n log n)`, and `O(n log n)` with `O(log n)` auxiliary space in the model used by this repository.

## Idea intuitiva

Start with quicksort speed but switch to heap sort before quicksort can hit its quadratic worst case.

## Pseudocodice

```text
quick sort until recursion depth limit; fall back to heap sort; finish small ranges with insertion sort
return sorted sequence
```

## Proprietà

| Proprietà | Valore |
|---|---|
| Best case | O(n log n) |
| Average case | O(n log n) |
| Worst case | O(n log n) |
| Complessità spaziale | O(log n) |
| Stabilità | non stabile |
| In-place | sì a livello interno |
| Adattività | no |

## Casi d'uso ideali

Generic unstable sorting where worst-case O(n log n) is required.

## Casi in cui è sconsigliato

When stability is required.

## Esempio pratico

```python
from sorting_lab.registry import get_algorithm

sort = get_algorithm("introsort")
assert sort([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]
```

## Eventuali limiti matematici

As a comparison-based method, it is subject to the Ω(n log n) lower bound in the general arbitrary-key model.
