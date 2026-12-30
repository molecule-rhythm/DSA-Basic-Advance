"""Complete Python List Operations & Important Conditions.

Covers every core Python list topic from The Complete Data Structures and
Algorithms Course in Python:
1. Traversing & modifying in place vs displaying temporarily
2. Empty list check (`if not lst:`)
3. Updating & inserting (`lst[i] = x`, `insert`, `append`, `extend`)
4. Slicing (`start:stop:step`, shallow copy `[:]`, reverse `[::-1]`)
5. Deleting safely (`pop`, `del`, `remove` guarded with `in`)
6. Searching safely (`in`, `index` guarded with `in`, `count`, linear search)
7. Sorting & reversing (`sort` vs `sorted`, `reverse`)
8. Useful built-ins & string conversion (`+`, `*`, `len`, `min`, `max`, `sum`, `split`/`join`)
9. List comprehensions (transform & filter)
10. Common interview gotcha: reference (`b = a`) vs copy (`b = a.copy()`)

Time & Space Complexity (n = len(list), k = len(other)):
- Access / update `lst[i]`: O(1) time        | O(1) space
- `append(x)` / `pop()`:    O(1) time        | O(1) space (amortized for append)
- `insert(i, x)`/`pop(i)`:  O(n) time        | O(1) space (shifts elements)
- `extend(other)`:          O(k) time        | O(1) extra space
- `in` / `index` / `remove`: O(n) time       | O(1) space
- `slice` / `copy`:         O(k) time        | O(k) space
- `sort()` / `sorted()`:    O(n log n) time  | O(n) space (Timsort)
- `reverse()`:              O(n) time        | O(1) space
"""

# ============================================================================
# 1. Traversing & Modifying a List
# ============================================================================

shoppingList = ["Milk", "Cheese", "Butter"]

for i in range(len(shoppingList)):
    # Reassigning shoppingList[i] PERMANENTLY updates the list in memory
    shoppingList[i] = shoppingList[i] + "+"
    print(shoppingList[i])          # Milk+, Cheese+, Butter+

    # Without reassignment, this only DISPLAYS "++" — it does NOT change the list!
    print(shoppingList[i] + "+")    # Milk++, Cheese++, Butter++

# Second loop shows the permanently updated list ("+" stayed, "++" did NOT)
print("\nAfter first loop:")
for item in shoppingList:
    print(item)                     # Milk+, Cheese+, Butter+


# ============================================================================
# 2. Important Condition: Checking an Empty List
# ============================================================================

empty = []

# A `for` loop runs once per item -> 0 items means the body runs 0 times
for item in empty:
    print("I am empty")             # never prints!

# Safe way to check if a list is empty:
if not empty:
    print("\nThe `empty` list has 0 items.")


# ============================================================================
# 3. Updating & Inserting Elements
# ============================================================================

# Update index 2 (Python lists allow mixed types: str + int in the same list!)
shoppingList[2] = 44                # ['Milk+', 'Cheese+', 44]

# Insert 11 at index 0 (beginning) -> shifts existing items right -> O(n)
shoppingList.insert(0, 11)          # [11, 'Milk+', 'Cheese+', 44]

# Append 55 at the end -> O(1) amortized
shoppingList.append(55)             # [11, 'Milk+', 'Cheese+', 44, 55]

# Extend adds every element from `newList` to the end -> O(k)
newList = [44, 55, 66]
shoppingList.extend(newList)        # [11, 'Milk+', 'Cheese+', 44, 55, 44, 55, 66]
print("\nAfter update/insert/extend:", shoppingList)


# ============================================================================
# 4. Slicing (lst[start:stop:step]) — stop index is EXCLUDED!
# ============================================================================

letters = ["a", "b", "c", "d", "e", "f"]
print("\nletters[1:4]:", letters[1:4])     # ['b', 'c', 'd'] (stops before index 4)
print("letters[:3]:", letters[:3])         # ['a', 'b', 'c'] (from start)
print("letters[3:]:", letters[3:])         # ['d', 'e', 'f'] (to end)
print("letters[::2]:", letters[::2])       # ['a', 'c', 'e'] (every 2nd item)
print("letters[::-1]:", letters[::-1])     # ['f', 'e', 'd', 'c', 'b', 'a'] (reversed copy)

# Slice assignment updates multiple items at once
letters[0:2] = ["x", "y"]                  # ['x', 'y', 'c', 'd', 'e', 'f']
print("After slice update:", letters)


# ============================================================================
# 5. Deleting Safely (avoid ValueError & IndexError!)
# ============================================================================

items = [10, 20, 30, 40, 20, 50]

# pop() removes & returns the LAST item -> O(1)
last = items.pop()                         # 50 | items = [10, 20, 30, 40, 20]

# Safe pop(index): check bounds first so it never crashes with IndexError
idx = 2
if 0 <= idx < len(items):
    removed_by_idx = items.pop(idx)        # 30 | items = [10, 20, 40, 20]

# del deletes by index (or slice) without returning the value
del items[0]                               # items = [20, 40, 20]

# Safe remove(value): removes FIRST match — check `in` first to avoid ValueError!
target = 20
if target in items:
    items.remove(target)                   # items = [40, 20]

missing = 999
if missing in items:
    items.remove(missing)                  # safely skipped!

# Safe pop on empty list: always check `if items:` before calling items.pop()
print("\nAfter safe deletions:", items, "| last popped:", last, "| removed idx 2:", removed_by_idx)


# ============================================================================
# 6. Searching Safely (`in`, `index`, `count`, linear search)
# ============================================================================

nums = [10, 25, 30, 25, 50]

# `in` checks membership -> True/False -> O(n)
print("\n25 in nums:", 25 in nums)         # True
print("99 in nums:", 99 in nums)           # False

# Always guard `.index()` with `in` to avoid ValueError
if 25 in nums:
    print("First index of 25:", nums.index(25))  # 1

print("Count of 25:", nums.count(25))      # 2


def linear_search(lst, value):
    """Return index of first match, or -1 if not found. O(n) time, O(1) space."""
    for i, item in enumerate(lst):
        if item == value:
            return i
    return -1


print("linear_search(nums, 30):", linear_search(nums, 30))  # 2
print("linear_search(nums, 99):", linear_search(nums, 99))  # -1


# ============================================================================
# 7. Sorting & Reversing
# ============================================================================
# Note: sorting a MIXED-type list (like ints + strs) raises TypeError in Python 3!

scores = [40, 10, 30, 20]

# sorted() returns a NEW sorted list (original stays unchanged)
sorted_scores = sorted(scores)
print("\nOriginal scores:", scores)          # [40, 10, 30, 20]
print("sorted(scores):", sorted_scores)    # [10, 20, 30, 40]

# sort() modifies the list IN PLACE and returns None!
scores.sort(reverse=True)                  # descending: [40, 30, 20, 10]
print("After sort(reverse=True):", scores)

# reverse() reverses IN PLACE and returns None!
scores.reverse()                           # [10, 20, 30, 40]
print("After reverse():", scores)


# ============================================================================
# 8. Operators, Built-Ins & String Conversion
# ============================================================================

a = [1, 2, 3]
b = [4, 5]
print("\na + b:", a + b)                   # [1, 2, 3, 4, 5] (concatenation)
print("[0] * 4:", [0] * 4)                 # [0, 0, 0, 0] (repetition)
print("len/min/max/sum:", len(a), min(a), max(a), sum(a))  # 3 1 3 6

# split() turns a string into a list; join() turns a list of strings back
sentence = "spam-spam-eggs"
parts = sentence.split("-")                # ['spam', 'spam', 'eggs']
print("split:", parts, "| join:", " ".join(parts))


# ============================================================================
# 9. List Comprehensions (clean Python shortcut for loops)
# ============================================================================
# Formula: [WHAT_TO_PUT for ITEM in LIST if CONDITION]
# Tip: Python checks the `if` filter FIRST, then transforms passing items.
# Time: O(n) | Space: O(n) (same as a normal `for` loop + .append())

base = [1, 2, 3, 4, 5]
squares = [x * x for x in base]            # [1, 4, 9, 16, 25]
evens = [x for x in base if x % 2 == 0]    # [2, 4]

# Filter FIRST (x > 2 keeps 3, 4, 5), THEN double -> [6, 8, 10]
# Same as:
#   doubled = []
#   for x in base:
#       if x > 2:
#           doubled.append(x * 2)
doubled = [x * 2 for x in base if x > 2]   # [6, 8, 10]

# Another filter + transform example
sample = [10, 5, 20, 3]
plus_one = [x + 1 for x in sample if x >= 10]  # [11, 21]

print("\nsquares:", squares, "| evens:", evens)
print("doubled (x > 2):", doubled, "| plus_one (x >= 10):", plus_one)


# ============================================================================
# 10. Common Gotcha: Reference (`b = a`) vs Copy (`b = a.copy()`)
# ============================================================================

original = [1, 2, 3]
same_ref = original          # points to the SAME list in memory!
independent_copy = original.copy()  # creates a separate copy (or original[:])

same_ref.append(99)          # ALSO changes `original`!
print("\noriginal:", original)                  # [1, 2, 3, 99]
print("independent_copy:", independent_copy)    # [1, 2, 3] (unchanged!)



# ============================================================================
# Quick Self-Checks (used by GitHub Actions CI)
# ============================================================================
if __name__ == "__main__":
    assert len(empty) == 0
    assert shoppingList == [11, "Milk+", "Cheese+", 44, 55, 44, 55, 66]
    assert letters == ["x", "y", "c", "d", "e", "f"]
    assert items == [40, 20]
    assert last == 50
    assert removed_by_idx == 30
    assert linear_search(nums, 30) == 2
    assert linear_search(nums, 99) == -1
    assert sorted_scores == [10, 20, 30, 40]
    assert scores == [10, 20, 30, 40]
    assert parts == ["spam", "spam", "eggs"]
    assert squares == [1, 4, 9, 16, 25]
    assert evens == [2, 4]
    assert doubled == [6, 8, 10]
    assert plus_one == [11, 21]
    assert original == [1, 2, 3, 99]
    assert independent_copy == [1, 2, 3]
    print("All listOperations checks passed!")
