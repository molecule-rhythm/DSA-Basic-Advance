"""Day 002 (2026-12-29) — Remove Element (LeetCode 27) [Easy] | Topic: Arrays & Lists

Problem:
Given a list of integers `nums` and an integer `val`, remove ALL occurrences
of `val` **in place** (without creating a new list and without using `.remove()`).
Return `k`, the count of elements that are NOT equal to `val`.
The first `k` elements of `nums` should hold those kept values.

Simple Explanation (matches today's traversal + in-place update lessons!):
Use two index pointers:
- `read`  walks through every element in `nums` (0 to len(nums) - 1).
- `write` remembers where the NEXT kept element should be placed.

Whenever `nums[read] != val`:
- Copy `nums[read]` into `nums[write]`
- Move `write` forward by `+1`
Whenever `nums[read] == val`:
- Skip it! (`write` stays waiting at that slot to be overwritten later.)

Worked Example (Hit & Trial Trace):
nums = [3, 2, 2, 3, 4], val = 3
- read = 0, nums[0] = 3 -> == 3 (skip)              | write = 0
- read = 1, nums[1] = 2 -> != 3 -> nums[0] = 2      | write = 1
- read = 2, nums[2] = 2 -> != 3 -> nums[1] = 2      | write = 2
- read = 3, nums[3] = 3 -> == 3 (skip)              | write = 2
- read = 4, nums[4] = 4 -> != 3 -> nums[2] = 4      | write = 3

Returns k = 3, and nums[:3] == [2, 2, 4]!

Time Complexity:  O(n) — single traversal through the list.
Space Complexity: O(1) — modifies `nums` in place, no extra list created.

Practice Question:
Move Zeroes (LeetCode 283) — Given a list `nums`, move all `0`s to the END
while keeping the relative order of non-zero elements in place.
(Hint: use the exact same `write` pointer pattern!)
"""


def remove_element(nums, val):
    """Remove all occurrences of `val` in place and return kept count `k`."""
    write = 0
    for read in range(len(nums)):
        if nums[read] != val:
            nums[write] = nums[read]
            write += 1
    return write


if __name__ == "__main__":
    # Test 1: matches worked example above
    nums1 = [3, 2, 2, 3, 4]
    k1 = remove_element(nums1, 3)
    assert k1 == 3
    assert nums1[:k1] == [2, 2, 4]

    # Test 2: empty list edge case
    nums2 = []
    assert remove_element(nums2, 1) == 0

    # Test 3: no matching elements (keep everything)
    nums3 = [1, 2, 3]
    k3 = remove_element(nums3, 99)
    assert k3 == 3
    assert nums3[:k3] == [1, 2, 3]

    # Test 4: all elements match (nothing kept)
    nums4 = [5, 5, 5]
    assert remove_element(nums4, 5) == 0

    print("All day_002_remove_element checks passed!")
