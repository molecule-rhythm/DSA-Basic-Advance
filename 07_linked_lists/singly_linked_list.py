"""Singly Linked List implementation with core operations.

Consolidated from the original week-1/day-1 files:
- linked_list.py, list.py, ll_append.py, ll_prepend.py,
  ll_pop.py, ll_pop_first.py, ll_get.py, ll_set.py, ll_insert.py

Bug fixes applied:
- insert() now fetches the previous Node via get_node() instead of get(),
  fixing the AttributeError when inserting in the middle of the list.
- set_value() now consistently returns True/False instead of value/False.
- pop_first() detaches temp.next before returning temp.data.
- All files standardized on `self.data` and 4-space indentation.

Time & Space Complexity (n = number of nodes):
- append:     O(1) time | O(1) space
- prepend:    O(1) time | O(1) space
- pop:        O(n) time | O(1) space
- pop_first:  O(1) time | O(1) space
- get:        O(n) time | O(1) space
- set_value:  O(n) time | O(1) space
- insert:     O(n) time | O(1) space  (O(1) at head/tail)
- print_list: O(n) time | O(1) space
"""

from typing import Any, Optional


class Node:
    """A single node in a singly linked list."""

    def __init__(self, data: Any) -> None:
        self.data = data
        self.next: Optional["Node"] = None


class LinkedList:
    """Singly Linked List maintaining head, tail, and length."""

    def __init__(self, value: Any = None) -> None:
        if value is None:
            self.head: Optional[Node] = None
            self.tail: Optional[Node] = None
            self.length = 0
        else:
            new_node = Node(value)
            self.head = new_node
            self.tail = new_node
            self.length = 1

    def to_list(self) -> list[Any]:
        """Return all node values as a Python list (handy for testing)."""
        values: list[Any] = []
        current = self.head
        while current is not None:
            values.append(current.data)
            current = current.next
        return values

    def print_list(self) -> None:
        """Print the list in `a -> b -> None` format."""
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    def append(self, value: Any) -> bool:
        """Add a new node to the end of the list. O(1) time."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            assert self.tail is not None
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True

    def prepend(self, value: Any) -> bool:
        """Add a new node to the start of the list. O(1) time."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.length += 1
        return True

    def pop(self) -> Any:
        """Remove and return the last node's value, or None if empty. O(n) time."""
        if self.length == 0 or self.head is None:
            return None
        temp = self.head
        prev = self.head
        while temp.next is not None:
            prev = temp
            temp = temp.next
        self.tail = prev
        self.tail.next = None
        self.length -= 1
        if self.length == 0:
            self.head = None
            self.tail = None
        return temp.data

    def pop_first(self) -> Any:
        """Remove and return the first node's value, or None if empty. O(1) time."""
        if self.length == 0 or self.head is None:
            return None
        temp = self.head
        self.head = self.head.next
        temp.next = None
        self.length -= 1
        if self.length == 0:
            self.tail = None
        return temp.data

    def get_node(self, index: int) -> Optional[Node]:
        """Return the Node at `index`, or None if out of bounds. O(n) time."""
        if index < 0 or index >= self.length:
            return None
        current = self.head
        for _ in range(index):
            assert current is not None
            current = current.next
        return current

    def get(self, index: int) -> Any:
        """Return the value at `index`, or None if out of bounds. O(n) time."""
        node = self.get_node(index)
        return node.data if node is not None else None

    def set_value(self, index: int, value: Any) -> bool:
        """Update the value at `index`. Return True if updated, else False. O(n) time."""
        node = self.get_node(index)
        if node is None:
            return False
        node.data = value
        return True

    def insert(self, index: int, value: Any) -> bool:
        """Insert a new node at `index`. Return True if inserted, else False."""
        if index < 0 or index > self.length:
            return False
        if index == 0:
            return self.prepend(value)
        if index == self.length:
            return self.append(value)
        new_node = Node(value)
        prev = self.get_node(index - 1)
        assert prev is not None
        new_node.next = prev.next
        prev.next = new_node
        self.length += 1
        return True


if __name__ == "__main__":
    ll = LinkedList(10)
    ll.append(20)
    ll.append(30)
    ll.prepend(5)
    assert ll.to_list() == [5, 10, 20, 30]

    assert ll.insert(2, 15) is True
    assert ll.to_list() == [5, 10, 15, 20, 30]
    assert ll.insert(0, 1) is True
    assert ll.insert(ll.length, 40) is True
    assert ll.insert(99, 100) is False
    assert ll.to_list() == [1, 5, 10, 15, 20, 30, 40]

    assert ll.get(0) == 1
    assert ll.get(3) == 15
    assert ll.get(99) is None

    assert ll.set_value(3, 16) is True
    assert ll.set_value(99, 0) is False
    assert ll.get(3) == 16

    assert ll.pop() == 40
    assert ll.pop_first() == 1
    assert ll.to_list() == [5, 10, 16, 20, 30]
    assert ll.length == 5

    ll.print_list()  # 5 -> 10 -> 16 -> 20 -> 30 -> None
    print("All singly_linked_list checks passed!")
