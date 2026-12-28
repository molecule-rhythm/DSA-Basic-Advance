"""Find the Kth Node from the End of a Linked List (Two Pointers).

Convention (0-indexed from the tail):
- k = 0 returns the last node (tail)
- k = 1 returns the second-to-last node
- k < 0 or k >= length returns None

Concept:
1. Move `fast` ahead by `k` steps.
2. Move both `slow` and `fast` forward by 1 step until `fast` reaches the tail.
3. `slow` now sits exactly `k` steps behind the tail.

Example (10 -> 20 -> 30):
k = 0 => 30
k = 1 => 20
k = 2 => 10
k = 3 => None

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import Any, Optional


class Node:
    """A single node in a singly linked list."""

    def __init__(self, data: Any) -> None:
        self.data = data
        self.next: Optional["Node"] = None


class LinkedList:
    """Minimal singly linked list for kth-from-end practice."""

    def __init__(self, value: Any) -> None:
        new_node = Node(value)
        self.head: Optional[Node] = new_node
        self.tail: Optional[Node] = new_node
        self.length = 1

    def append(self, value: Any) -> None:
        """Append a node to the end of the list."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            assert self.tail is not None
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1

    def kth_from_end(self, k: int) -> Any:
        """Return the value `k` steps from the tail (0-indexed), or None."""
        if self.head is None or k < 0 or k >= self.length:
            return None

        slow = self.head
        fast = self.head

        for _ in range(k):
            assert fast is not None
            fast = fast.next

        while fast is not None and fast.next is not None:
            assert slow is not None
            slow = slow.next
            fast = fast.next

        assert slow is not None
        return slow.data


if __name__ == "__main__":
    ll = LinkedList(10)
    ll.append(20)
    ll.append(30)
    assert ll.kth_from_end(0) == 30
    assert ll.kth_from_end(1) == 20
    assert ll.kth_from_end(2) == 10
    assert ll.kth_from_end(3) is None
    assert ll.kth_from_end(-1) is None

    print("All kth_from_end checks passed!")
