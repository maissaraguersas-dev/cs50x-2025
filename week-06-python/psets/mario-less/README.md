# Problem Set 6 — Mario, less comfortable (Python)

## Problem statement (summary)
CS50x 2025 (`psets/6/mario/less/`): the Week 1 Mario pyramid in Python — height 1–8, right-aligned, one `#`-run per row, re-prompting on bad input.

## Algorithmic approach
A `while True` loop with `try/except ValueError` re-prompts until `int(input(...))` parses and lands in [1, 8]. Each row is composed with string repetition: `" " * (height - i) + "#" * i`. Python's `int()` raising on non-numeric input replaces C's `get_int` re-prompting.

## Complexity analysis
- **Time:** O(h²) characters printed (h ≤ 8).
- **Space:** O(h) per row string.

## Exact run command
```bash
cd week-06-python/psets/mario-less
python3 mario.py
```
