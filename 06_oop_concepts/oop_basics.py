"""Basic Object-Oriented Programming (OOP) example in Python.

Demonstrates how a class groups data (attributes) and behavior (methods)
together — the foundation for building custom data structures like
Node, LinkedList, Stack, Queue, and Tree.

Time Complexity: O(1) for creating an object and calling describe().
Space Complexity: O(1) per Cookie instance.
"""


class Cookie:
    """Represents a simple cookie with a flavor and size."""

    def __init__(self, flavor: str, size: str) -> None:
        self.flavor = flavor
        self.size = size

    def describe(self) -> str:
        """Return a short description of the cookie."""
        return f"A {self.size} {self.flavor} cookie."


if __name__ == "__main__":
    cookie_one = Cookie("chocolate chip", "large")
    cookie_two = Cookie("oatmeal raisin", "medium")
    print(cookie_one.describe())  # A large chocolate chip cookie.
    print(cookie_two.describe())  # A medium oatmeal raisin cookie.
