# Problem Set 1 — Mario (more comfortable)

## Problem statement (summary)
CS50x 2025, Problem Set 1 (`psets/1/mario/more/`): print Mario's double pyramid. Given a height in [1, 8], each row `i` contains `i` hashes, two spaces, and `i` hashes again, right-aligned on the left side — the shape at the end of World 1-1 with the pipe gap in the middle.

## Algorithmic approach
Same validated-input loop as Mario-less (`do/while` + `get_int` in [1, 8]). Each row is composed left-to-right: `height - i` spaces, `i` hashes, the literal `"  "` gap, `i` hashes, newline. Building the row in one pass keeps the code linear in the number of characters printed.

## Complexity analysis
- **Time:** O(h²) characters printed for height h; at most ~192 characters for h = 8.
- **Space:** O(1).

## Exact run command
```bash
cd week-01-c/psets/mario-more
make mario
./mario
```
