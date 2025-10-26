# Funny Puzzle (HW8 - Search)

This repository contains an assignment implementation for sliding-tile puzzles within a 3x3 grid (8-puzzle and variants with fewer tiles). The main program is in `funny_puzzle.py` and a test suite is provided in `test_funny_puzzle.py`.

## Files

- `funny_puzzle.py` — solver utilities and A* implementation using pluggable heuristics.
- `test_funny_puzzle.py` — unit tests (uses Python's `unittest`).

## Puzzle variants supported

`funny_puzzle` accepts any 9-element list representing a 3x3 board. Tiles must be integers in [0..9]. Zero (`0`) represents an empty cell.

The code detects the number of non-zero tiles and builds the goal accordingly. Examples:

- 8-tile (classic 8-puzzle) goal: `[1, 2, 3, 4, 5, 6, 7, 8, 0]`
- 6-tile goal example: `[1, 2, 3, 4, 5, 6, 0, 0, 0]`

`state_check(state)` will validate the state and return the inferred goal as a `tuple`. It raises `ValueError` for invalid inputs (wrong length, repeated non-zero tiles, non-consecutive non-zero tiles, out-of-range values).

## How to run

From the repository root (PowerShell on Windows):

```powershell
# Run the full test suite
python -m unittest -v

# Run a single test class or test
python -m unittest test_funny_puzzle.TestFunnyPuzzle.test_solve_trivial_and_small -v
```

You can also call the solver directly from Python, for example:

```powershell
python -c "import funny_puzzle as fp; fp.solve([1,2,3,4,5,6,7,8,0])"
```

Or interactively in a Python REPL:

```powershell
python
>>> import funny_puzzle as fp
>>> fp.solve([1,2,3,4,5,6,0,7,8])
```

## Expected printing format (from `solve`)

When `solve` is called it prints output in the following structure (this formatting is used by the tests):

1. A single `True` or `False` on its own line. `True` means a path to the inferred goal was found; `False` means no solution was found (or the puzzle was invalid).
2. If `True`, each step along the path is printed on its own line as a Python list followed by `h=<heuristic value> moves: <g value>`. Example:

   [1, 2, 3, 4, 5, 6, 7, 8, 0] h=0 moves: 0

3. Finally the solver prints the maximum queue length it reached, e.g.:

   Max queue length: 12

Tests capture this printed output and assert presence of the `True`/`False` line and the expected state/move prints. Avoid adding extra debugging prints to ensure test stability.

## Heuristics

`funny_puzzle.py` exposes these heuristic functions:

- `get_manhattan_distance(from_state, to_state)` — sum of Manhattan distances.
- `sum_of_squares_distance(from_state, to_state)` — sum of squared grid distances.
- `naive_heuristic(...)` — currently returns 0.

`solve` accepts a `heuristic` parameter so you can experiment.

## Adding tests and cases

- `test_funny_puzzle.py` contains examples for 8-tile and reduced-tile goals, solvable and unsolvable cases.
- To add more cases, add new `unittest` methods or parameterized tests that call `fp.solve(...)` and capture `stdout` (the tests use `contextlib.redirect_stdout` to assert printed lines).

## Notes

- The program uses a simple A* implementation with a binary heap (Python `heapq`).
- The solver returns printed output (it does not return data structures). If you prefer programmatic access to solutions, consider modifying `solve` to return a tuple with `(found: bool, path: list, max_queue_len: int)` and keep printing for backward compatibility.

If you'd like, I can:

- Add a small CLI wrapper that accepts a board from command line arguments.
- Convert `solve` to return a structured result object and update tests accordingly.
- Add a GitHub Actions workflow to run the tests automatically on push.

