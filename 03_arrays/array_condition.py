"""1D and 2D Array Operations — Access, Search, Reverse, Insert, and Delete.

Covers the core array operations from The Complete Data Structures and
Algorithms Course in Python:
- 1D arrays (`array.array`): access, linear search, remove, index, reverse
- 2D arrays (`numpy.ndarray`): create, append row, access, traverse, search, delete column

Important edge cases added:
- Negative index checks (`index < 0`, `row_index < 0`, `col_index < 0`)
- Empty 2D array check (`len(arr) == 0`) before calling `arr[0]`

Time & Space Complexity (n = elements in 1D, r = rows, c = cols in 2D):
- 1D access by index:    O(1) time     | O(1) space
- 1D linear search:      O(n) time     | O(1) space
- 1D remove / reverse:   O(n) time     | O(1) space
- 2D access by index:    O(1) time     | O(1) space
- 2D traverse / search:  O(r * c) time | O(1) space
- 2D append / delete:    O(r * c) time | O(r * c) space (creates a new array)
"""

from array import array
import numpy as np


# ============================================================================
# PART 1: 1D Array Operations (using Python's built-in `array` module)
# ============================================================================

myarr = array("i", [10, 2, 30, 10, 5])


def access_element(arr, index):
    """Print the element at `index`, safely blocking invalid indexes."""
    # Check BOTH negative indexes (< 0) and too-large indexes (>= len)
    if index < 0 or index >= len(arr):
        print("There is no element at this index")
        return None
    print(arr[index])
    return arr[index]


# Valid access -> 2 | Invalid indexes -> handled safely
access_element(myarr, 1)   # 2
access_element(myarr, -1)  # There is no element at this index
access_element(myarr, 10)  # There is no element at this index


def linear_search(arr, target):
    """Return the index of the FIRST occurrence of `target`, or -1 if missing."""
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    # Must stay OUTSIDE the loop so every element is checked first
    return -1


print("First index of 10:", linear_search(myarr, 10))  # 0

# Remove the FIRST matching value (2) -> shifts later elements left
# Note: raises ValueError if the value does not exist
myarr.remove(2)
print("After remove(2):", myarr)  # array('i', [10, 30, 10, 5])

# Built-in search: returns the FIRST index of 10 (raises ValueError if missing)
print("myarr.index(10):", myarr.index(10))  # 0

# Reverse the array IN PLACE (modifies myarr directly)
myarr.reverse()
print("After reverse():", myarr)  # array('i', [5, 10, 30, 10])


# ============================================================================
# PART 2: 2D Array Operations (using NumPy)
# ============================================================================

twoDArray = np.array([
    [1, 2, 3],      # row 0 -> len(twoDArray[0]) == 3 columns
    [20, 30, 40],   # row 1
    [40, 30, 60],   # row 2
])
print("Original 2D array:\n", twoDArray)

# Append a new row at the bottom (axis=0 means row, axis=1 means column)
# Note: np.append() returns a NEW array, so store it in a variable
newTwoDArray = np.append(twoDArray, [[60, 80, 90]], axis=0)
print("After appending row (axis=0):\n", newTwoDArray)

# Example of inserting a row at index 1 instead of the end:
# newTwoDArray = np.insert(twoDArray, 1, [[60, 80, 90]], axis=0)


def access_2d_array(arr, row_index, col_index):
    """Print element at (row_index, col_index), checking empty & negative cases."""
    # Check len(arr) == 0 first so arr[0] never crashes on an empty grid
    if (
        len(arr) == 0
        or row_index < 0
        or row_index >= len(arr)
        or col_index < 0
        or col_index >= len(arr[0])
    ):
        print("Incorrect index")
        return None
    print(arr[row_index][col_index])
    return arr[row_index][col_index]


access_2d_array(twoDArray, 1, 2)   # 40
access_2d_array(twoDArray, -1, 0)  # Incorrect index
access_2d_array(twoDArray, 3, 0)   # Incorrect index


def traverse_2d_array(arr):
    """Visit every element row by row (outer loop = rows, inner loop = cols)."""
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            print(arr[i][j])


print("Traversing 2D array:")
traverse_2d_array(twoDArray)


def search_2d_array(arr, value):
    """Search row by row and return where `value` is first found."""
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if arr[i][j] == value:
                return f"Value {value} found at row {i}, col {j}"
    return "Element not found"


print(search_2d_array(twoDArray, 60))   # Value 60 found at row 2, col 2
print(search_2d_array(twoDArray, 999))  # Element not found

# Delete column index 1 (axis=1 means column) -> returns a NEW array
newTDarray = np.delete(twoDArray, 1, axis=1)
print("After deleting column 1 (axis=1):\n", newTDarray)


# ============================================================================
# Quick Self-Checks (used by GitHub Actions CI)
# ============================================================================
if __name__ == "__main__":
    assert access_element(array("i", [10, 2, 30]), 1) == 2
    assert access_element(array("i", [10, 2, 30]), -1) is None
    assert linear_search(array("i", [10, 2, 30]), 30) == 2
    assert linear_search(array("i", [10, 2, 30]), 99) == -1
    assert access_2d_array(twoDArray, 1, 2) == 40
    assert access_2d_array(twoDArray, -1, 0) is None
    assert access_2d_array(np.array([]), 0, 0) is None
    assert search_2d_array(twoDArray, 60) == "Value 60 found at row 2, col 2"
    assert search_2d_array(twoDArray, 999) == "Element not found"
    assert newTDarray.shape == (3, 2)
    print("All array_condition checks passed!")
