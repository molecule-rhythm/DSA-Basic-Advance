# Linked Lists

A **linked list** stores elements inside nodes where each node holds a value (`data`) and a reference (`next`) to the next node. Unlike Python lists/arrays, nodes do not need contiguous memory.

## Course Topics Checklist
- [x] Singly Linked List (`append`, `prepend`, `pop`, `pop_first`, `get`, `set_value`, `insert`, `print_list`)
- [ ] Singly Linked List (`remove`, `reverse`)
- [ ] Circular Singly Linked List
- [ ] Doubly Linked List
- [ ] Circular Doubly Linked List
- [x] Interview Problem: Detect Cycle (`detect_cycle.py`)
- [x] Interview Problem: Find Middle Node (`find_middle_node.py`)
- [x] Interview Problem: Kth Node from End (`kth_from_end.py`)
- [ ] Interview Problems: Remove Duplicates, Partition, Sum Lists, Intersection

## Files
| File | Topic | Time | Space |
| --- | --- | --- | --- |
| `singly_linked_list.py` | Full SLL implementation & assertions | O(1)–O(n) | O(1) |
| `detect_cycle.py` | Floyd's cycle detection (slow/fast pointers) | O(n) | O(1) |
| `find_middle_node.py` | Middle node (slow/fast pointers) | O(n) | O(1) |
| `kth_from_end.py` | Kth node from tail (0-indexed, two pointers) | O(n) | O(1) |

## Next Practice Question
Implement `remove(index)` and `reverse()` inside [singly_linked_list.py](singly_linked_list.py).
- **Hint for `reverse()`**: Use three pointers (`prev`, `current`, `next_node`) and swap `head` and `tail`.
