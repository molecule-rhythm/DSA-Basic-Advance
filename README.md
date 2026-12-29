# code-to-complexity

[![Python Checks](https://github.com/molecule-rhythm/code-to-complexity/actions/workflows/python-checks.yml/badge.svg)](https://github.com/molecule-rhythm/code-to-complexity/actions/workflows/python-checks.yml)
![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Status: Active](https://img.shields.io/badge/Status-Learning%20Daily-orange)

A clean, structured **Python** repository for mastering Data Structures and Algorithms from fundamentals to advanced interview prep, following [**The Complete Data Structures and Algorithms Course in Python**](https://www.udemy.com/course/data-structures-and-algorithms-bootcamp-in-python/) (Udemy — Elshad Karimov).

---

## Goals
- Implement core data structures and algorithms from scratch in clean, readable Python.
- Document every file with a **plain-English explanation**, **worked example**, **Time & Space complexity**, and `assert` checks.
- Stay consistent with **at least one problem per day** inside [`daily_practice/`](daily_practice/).

---

## Repository Structure

```text
code-to-complexity/
├── .github/
│   ├── workflows/python-checks.yml   # Automated CI that runs every Python script
│   └── pull_request_template.md      # PR checklist for daily & topic commits
├── 01_big_o_notation/                # Time & space complexity analysis
├── 02_recursion/                     # Call stack, base cases, interview problems
├── 03_arrays/                        # 1D/2D arrays, Python lists, matrix problems
├── 04_dictionaries/                  # Hash maps in Python & dictionary problems
├── 05_tuples_and_sets/               # Immutability, set operations & problems
├── 06_oop_concepts/                  # Classes & OOP for building data structures
├── 07_linked_lists/                  # Singly, circular, doubly linked lists
├── 08_stacks_and_queues/             # Stack, queue, circular queue, deque
├── 09_trees/                         # Binary tree, BST, AVL, Heap, Trie
├── 10_hashing/                       # Hash functions & collision resolution
├── 11_sorting_and_searching/         # Sorting algorithms, linear & binary search
├── 12_graphs/                        # BFS, DFS, shortest paths, topo sort, MST
├── 13_greedy_algorithms/             # Activity selection, coin change, knapsack
├── 14_divide_and_conquer/            # Divide & conquer problem patterns
├── 15_dynamic_programming/           # Memoization, tabulation, classic & hard DP
├── daily_practice/                   # 1+ DSA problem per day (Easy -> Hard)
├── CONTRIBUTING.md                   # Contribution & PR conventions
└── LICENSE                           # MIT License
```

> **Ordering note:** `01_big_o_notation` comes before `02_recursion` so every solution can be analyzed for complexity from day one.

---

## Course Progress

| # | Topic | Status | Key Files |
| --- | --- | --- | --- |
| 01 | [Big O Notation](01_big_o_notation/) | ⏳ Not started | — |
| 02 | [Recursion](02_recursion/) | ⏳ Not started | — |
| 03 | [Arrays & Python Lists](03_arrays/) | 🟡 In progress | [`empty_array.py`](03_arrays/empty_array.py), [`traversal_operation.py`](03_arrays/traversal_operation.py), [`array_condition.py`](03_arrays/array_condition.py) |
| 04 | [Dictionaries](04_dictionaries/) | ⏳ Not started | — |
| 05 | [Tuples & Sets](05_tuples_and_sets/) | ⏳ Not started | — |
| 06 | [OOP Concepts](06_oop_concepts/) | 🟡 In progress | [`oop_basics.py`](06_oop_concepts/oop_basics.py) |
| 07 | [Linked Lists](07_linked_lists/) | 🟡 In progress | [`singly_linked_list.py`](07_linked_lists/singly_linked_list.py), [`detect_cycle.py`](07_linked_lists/detect_cycle.py), [`find_middle_node.py`](07_linked_lists/find_middle_node.py), [`kth_from_end.py`](07_linked_lists/kth_from_end.py) |
| 08 | [Stacks & Queues](08_stacks_and_queues/) | ⏳ Not started | — |
| 09 | [Trees](09_trees/) | ⏳ Not started | — |
| 10 | [Hashing & Hash Tables](10_hashing/) | ⏳ Not started | — |
| 11 | [Sorting & Searching](11_sorting_and_searching/) | ⏳ Not started | — |
| 12 | [Graphs](12_graphs/) | ⏳ Not started | — |
| 13 | [Greedy Algorithms](13_greedy_algorithms/) | ⏳ Not started | — |
| 14 | [Divide & Conquer](14_divide_and_conquer/) | ⏳ Not started | — |
| 15 | [Dynamic Programming](15_dynamic_programming/) | ⏳ Not started | — |
| — | [Daily Practice](daily_practice/) | 🟢 Active (Day 002) | [`day_001_two_sum.py`](daily_practice/day_001_two_sum.py), [`day_002_remove_element.py`](daily_practice/day_002_remove_element.py) |

---

## Big O Quick Reference

| Complexity | Name | Example |
| --- | --- | --- |
| `O(1)` | Constant | Array index access, dict lookup, linked list prepend |
| `O(log n)` | Logarithmic | Binary search |
| `O(n)` | Linear | Single loop traversal, Floyd's cycle detection |
| `O(n log n)` | Linearithmic | Merge sort, Timsort (`list.sort()`) |
| `O(n²)` | Quadratic | Nested loops over the same list |
| `O(2ⁿ)` | Exponential | Naive recursive Fibonacci |

---

## Getting Started

Requires **Python 3.10+**. Clone the repo and run any file directly:

```bash
git clone https://github.com/molecule-rhythm/code-to-complexity.git
cd code-to-complexity

python 07_linked_lists/singly_linked_list.py
python 07_linked_lists/detect_cycle.py
python daily_practice/day_001_two_sum.py
```

Every pull request automatically runs **Python Checks** (`.github/workflows/python-checks.yml`) to verify all scripts pass.

---

## Daily Practice

- Tracked in [`daily_practice/README.md`](daily_practice/README.md).
- Latest: **Day 002** — [`day_002_remove_element.py`](daily_practice/day_002_remove_element.py) *(Easy · Arrays & Lists / Two Pointers · `O(n)` time / `O(1)` space)*.

---

## Contributing & License

- See [`CONTRIBUTING.md`](CONTRIBUTING.md) for file structure, naming, and PR conventions.
- Released under the [MIT License](LICENSE).
