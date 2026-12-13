# Problem Set 6 — Cash (Python)

## Problem statement (summary)
CS50x 2025 (`psets/6/cash/`): greedy coin change in Python. Input is a dollar amount like `0.41`; output is the minimum coin count. Non-numeric and negative input re-prompts.

## Algorithmic approach
A `try/except` loop reads until a non-negative float parses, then `round(change * 100)` converts to integer cents (the `round` fixes binary-float drift: `0.41*100` is 40.99999...). A `for` over `(25, 10, 5, 1)` uses divmod-style arithmetic — `coins += cents // coin; cents %= coin` — which is the greedy algorithm with no per-coin loop nesting.

## Complexity analysis
- **Time:** O(1) — always exactly 4 coin iterations.
- **Space:** O(1).

## Exact run command
```bash
cd week-06-python/psets/cash
python3 cash.py
```
`0.41` → 4; `23` → 92; `4.2` → 18.
