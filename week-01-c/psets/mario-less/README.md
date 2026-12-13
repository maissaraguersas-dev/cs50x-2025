# Problem Set 1 — Mario (less comfortable)

## Problem statement (summary)
CS50x 2025, Problem Set 1 (`psets/1/mario/less/`): recreate the pyramid of hashes at the end of World 1-1 in Super Mario Bros. The user first enters a height between 1 and 8 inclusive (re-prompting otherwise), then the program prints a right-aligned pyramid where row `i` has `i` hashes preceded by `height - i` spaces.

## Algorithmic approach
Input validation uses a `do/while` loop around `get_int` that repeats until the value is in [1, 8] — this also handles non-numeric input because `get_int` itself re-prompts. The pyramid is drawn with nested loops: the outer loop walks rows 1..height, the first inner loop prints the `height - i` leading spaces, and the second inner loop prints `i` hashes. A newline ends each row.

## Complexity analysis
- **Time:** O(h²) — the program prints h rows of up to 2h characters (spaces + hashes), i.e. Θ(h²) output. h ≤ 8, so this is at most 128 characters.
- **Space:** O(1) apart from a 4-byte int.

## Exact run command
```bash
cd week-01-c/psets/mario-less
make mario
./mario
```
Height 8 produces the classic full pyramid; height 0, 9, -1, or `abc` re-prompt.
