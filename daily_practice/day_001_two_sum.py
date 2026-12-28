"""Day 001 (2026-12-28) — Two Sum [Easy] | Topic: Arrays & Dictionaries

Problem:
Given a list of integers `nums` and an integer `target`, return the indices
of the two numbers that add up to `target`. Assume exactly one solution
exists, and you cannot use the same element twice.

Simple Explanation:
Instead of checking every pair with two loops (O(n^2)), walk through the list
once while keeping a dictionary (`seen`) that maps each number we already saw
to its index.
For each number `num`, compute `need = target - num`.
- If `need` is already in `seen`, we found the pair! Return `[seen[need], i]`.
- Otherwise, store `seen[num] = i` and keep going.

Example:
nums = [2, 7, 11, 15], target = 9
- i = 0, num = 2  -> need = 7  (not in seen) -> seen = {2: 0}
- i = 1, num = 7  -> need = 2  (in seen!)    -> return [0, 1]

Time Complexity: O(n)  — one pass through the list, O(1) average dict lookup.
Space Complexity: O(n) — dictionary stores up to n seen numbers.

Practice Question:
Contains Duplicate — Given an integer list `nums`, return True if any value
appears at least twice, and False if every element is distinct.
(Hint: Use a Python `set` for O(n) time and O(n) space.)
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    """Return indices of the two numbers in `nums` that add up to `target`."""
    seen: dict[int, int] = {}
    for index, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], index]
        seen[num] = index
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    print("All day_001_two_sum checks passed!")
