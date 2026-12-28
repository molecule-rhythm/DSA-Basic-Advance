"""Creating and Inserting into NumPy Arrays.

Simple Explanation:
- NumPy arrays store items of the **same data type** in contiguous memory,
  which makes math and large data operations very fast.
- Unlike Python lists, NumPy arrays have a **fixed size**.
  So `np.insert()` and `np.append()` do NOT modify the original array —
  they build and return a **new array**. Always save the result back to a
  variable (example: `arr = np.insert(arr, index, value)`).

Syntax:
- Empty array:  `np.array([], dtype=int)`
- Insert:       `np.insert(array, index, value)`
- Append (end): `np.append(array, value)`

Time & Space Complexity:
- Creating an empty array:  O(1) time | O(1) space
- Creating with n elements: O(n) time | O(n) space
- `np.insert` / `np.append`: O(n) time | O(n) space (creates a new copy)

Practice Question:
Start with `arr = np.array([10, 20, 30])`.
1. Insert `5` at the beginning (index `0`).
2. Append `40` at the end.
3. Delete `20` using `np.delete(arr, index)`.
"""

import numpy as np

# 1. Create an empty integer NumPy array
empty_arr = np.array([], dtype=int)
print("Empty array:", empty_arr)  # []

# 2. Create a NumPy array with initial values
mynpr1 = np.array([5, 4, 6])
print("Original array:", mynpr1)  # [5 4 6]

# 3. Insert 99 at index 1 (middle)
# Note: np.insert() returns a NEW array, so reassign it to mynpr1
mynpr1 = np.insert(mynpr1, 1, 99)
print("After inserting 99 at index 1:", mynpr1)  # [ 5 99  4  6]

# 4. Insert 10 at index 0 (beginning)
mynpr1 = np.insert(mynpr1, 0, 10)
print("After inserting 10 at index 0:", mynpr1)  # [10  5 99  4  6]

# 5. Append 50 at the end
mynpr1 = np.append(mynpr1, 50)
print("After appending 50 at the end:", mynpr1)  # [10  5 99  4  6 50]

# Quick self-checks
assert empty_arr.size == 0
assert mynpr1.tolist() == [10, 5, 99, 4, 6, 50]
print("All empty_array checks passed!")
