"""Detect Cycle in a Linked List (Floyd's Tortoise and Hare Algorithm).

Concept:
Use two pointers starting at `head`:
- `slow` moves 1 step at a time.
- `fast` moves 2 steps at a time.
If there is a cycle, `fast` will eventually lap and meet `slow`.
If `fast` reaches None, there is no cycle.

Example:
10 -> 20 -> 30 -> (back to 10)  => True
10 -> 20 -> None                => False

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
    """Minimal singly linked list for cycle detection practice."""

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

    def has_loop(self) -> bool:
        """Return True if the linked list contains a cycle, else False."""
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            assert slow is not None
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False


if __name__ == "__main__":
    ll = LinkedList(10)
    ll.append(20)
    ll.append(30)
    assert ll.has_loop() is False

    # Create a cycle: 30 -> 10
    assert ll.tail is not None
    ll.tail.next = ll.head
    assert ll.has_loop() is True

    print("All detect_cycle checks passed!")
