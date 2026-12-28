"""Find the Middle Node of a Linked List (Slow & Fast Pointers).

Concept:
Move `slow` by 1 step and `fast` by 2 steps.
When `fast` reaches the end of the list, `slow` is at the middle.
For an even number of nodes, this returns the second middle node
(matching LeetCode 876: Middle of the Linked List).

Example:
10 -> 20 -> 30 -> 40 -> 50       => 30
10 -> 20 -> 30 -> 40 -> 50 -> 60 => 40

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
    """Minimal singly linked list for middle-node practice."""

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

    def middle_node(self) -> Any:
        """Return the middle node's value, or None if the list is empty."""
        if self.head is None:
            return None
        slow = self.head
        fast = self.head
        while fast is not None and fast.next is not None:
            assert slow is not None
            slow = slow.next
            fast = fast.next.next
        assert slow is not None
        return slow.data


if __name__ == "__main__":
    ll = LinkedList(10)
    ll.append(20)
    ll.append(30)
    ll.append(40)
    ll.append(50)
    assert ll.middle_node() == 30

    ll.append(60)
    assert ll.middle_node() == 40

    print("All find_middle_node checks passed!")
