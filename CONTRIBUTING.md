# Contributing Guidelines

Thanks for keeping **code-to-complexity** clean and easy to learn from!

## Adding a Topic Solution
1. Place the file inside the matching numbered folder (`01_big_o_notation/` through `15_dynamic_programming/`).
2. Use clear `snake_case` filenames (e.g., `binary_search.py`, `reverse_linked_list.py`).
3. Include a top docstring explaining:
   - The concept in simple English
   - A small worked example
   - **Time Complexity** and **Space Complexity**
4. Add lightweight `assert` tests inside `if __name__ == "__main__":`.
5. Update the progress table in the root `README.md` and the folder's `README.md`.

## Adding a Daily Practice Problem
1. Create a file in `daily_practice/` named `day_XXX_problem_name.py`.
2. Follow the template in [`daily_practice/README.md`](daily_practice/README.md).
3. Add a new row to the log table in `daily_practice/README.md`.

## Git & Pull Request Workflow
- Work on a feature branch (e.g., `daily/day-002-contains-duplicate` or `topic/big-o-notes`).
- Write clear, meaningful commit messages:
  - `feat: add day 002 contains duplicate solution`
  - `refactor: simplify linked list insert logic`
  - `docs: update Big O cheat sheet`
- Open a pull request against `main`, make sure the **Python Checks** CI passes, and merge only after review.
