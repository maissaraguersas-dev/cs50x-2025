# Problem Set 6 — Readability (Python)

## Problem statement (summary)
CS50x 2025 (`psets/6/readability/`): Coleman-Liau grade level in Python, with the same Before Grade 1 / Grade 16+ clamps.

## Algorithmic approach
Three comprehensions count letters (`c.isalpha()`), words (`text.split()`), and sentences (`.!?`). The formula `0.0588*L − 0.296*S − 15.8` is computed with float math and Python's banker's `round()`; `max(1, len(...))` guards the degenerate empty-text case.

## Complexity analysis
- **Time:** O(n); **Space:** O(n).

## Exact run command
```bash
cd week-06-python/psets/readability
python3 readability.py
```
