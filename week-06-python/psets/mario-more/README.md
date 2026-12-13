# Problem Set 6 — Mario, more comfortable (Python)

## Problem statement (summary)
CS50x 2025 (`psets/6/mario/more/`): the double pyramid with two-space gap, in Python, with validated height 1–8.

## Algorithmic approach
Same input loop as Mario-less. Each row builds the left half (`spaces + hashes`), then prints `row + "  " + row` — one string built once, reused twice.

## Complexity analysis
- **Time:** O(h²); **Space:** O(h) per row.

## Exact run command
```bash
cd week-06-python/psets/mario-more
python3 mario.py
```
