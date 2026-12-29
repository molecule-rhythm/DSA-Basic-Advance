# Python Lists

A Python **list** is a built-in, dynamic, ordered collection that can hold mixed data types (unlike `array.array` or `np.array`, which store one type).

## Course Topics Checklist
- [x] Creating, indexing, traversing, and updating lists (`listOperations.py`)
- [x] Slicing lists (`listOperations.py`)
- [x] Common methods: `insert`, `append`, `extend`, `pop`, `remove`, `del`, `sort`, `reverse` (`listOperations.py`)
- [x] Searching: `in`, `index`, `count`, linear search (`listOperations.py`)
- [x] List comprehensions & reference vs copy (`listOperations.py`)
- [ ] List vs `array.array` vs `numpy.ndarray` comparison
- [ ] Practice problems: average temperature, missing number, Two Sum, max product, duplicates

## Quick Time Complexity Reference
| Operation | Time | Notes |
| --- | --- | --- |
| Access `lst[i]` | `O(1)` | Direct index jump |
| `append(x)` | `O(1)` amortized | Adds to end |
| `pop()` | `O(1)` | Removes from end |
| `insert(i, x)` / `pop(i)` | `O(n)` | Shifts later elements |
| `extend(other)` | `O(k)` | `k = len(other)` |
| `remove(x)` / `x in lst` | `O(n)` | Linear scan |
| `sort()` / `sorted()` | `O(n log n)` | Timsort |
| `reverse()` | `O(n)` | In-place |
