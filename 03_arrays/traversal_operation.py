"""Array Traversal Operation.

Simple Explanation (So You Never Forget!):
Think of an array like a row of numbered lockers:
    index:  0    1    2    3
    value: [10] [20] [30] [40]

**Traversal** simply means visiting EVERY locker **exactly once**, from
the first element (index 0) to the last element (index n - 1), without
skipping any.

You use traversal whenever you need to:
- print all elements
- calculate a sum or average
- find the maximum or minimum
- search for a value

Example:
arr = [10, 20, 30, 40]
- Step 1: visit index 0 -> 10
- Step 2: visit index 1 -> 20
- Step 3: visit index 2 -> 30
- Step 4: visit index 3 -> 40

3 Ways to Traverse in Python / NumPy:
1. By value:      `for element in arr:`          (best when you only need values)
2. By index:      `for i in range(len(arr)):`    (best when you need the index)
3. Both together: `for i, val in enumerate(arr):` (cleanest Pythonic way)

Time Complexity:  O(n) — we visit each of the `n` elements exactly once.
Space Complexity: O(1) — we only use a loop variable, no extra array is created.

Practice Question:
Write a function `count_greater_than(arr, target)` using traversal that
returns how many elements in `arr` are strictly greater than `target`.
(Example: `arr = [10, 25, 5, 40], target = 15` => `2`.)
"""

from array import array
from typing import Sequence


def traverse_values(arr: Sequence[int] | array) -> list[int]:
    """Visit each element by value and print it.

    Printing itself is O(n) time and O(1) extra space; this helper also
    collects the visited values into a list (O(n) space) for the assert test.
    """
    visited: list[int] = []
    for element in arr:
        print(element)
        visited.append(element)
    return visited


def traverse_with_index(arr: Sequence[int] | array) -> None:
    """Visit each element using its index `0` to `len(arr) - 1`."""
    for index in range(len(arr)):
        print(f"index {index} -> {arr[index]}")


def traverse_enumerate(arr: Sequence[int] | array) -> None:
    """Visit both index and value together (clean Pythonic style)."""
    for index, value in enumerate(arr):
        print(f"arr[{index}] = {value}")


if __name__ == "__main__":
    # Works identically with a Python list, array.array, or NumPy array!
    numbers = array("i", [10, 20, 30, 40])

    print("--- Traverse by value ---")
    result = traverse_values(numbers)
    assert result == [10, 20, 30, 40]

    print("--- Traverse by index ---")
    traverse_with_index(numbers)

    print("--- Traverse with enumerate ---")
    traverse_enumerate(numbers)

    print("All traversal_operation checks passed!")
