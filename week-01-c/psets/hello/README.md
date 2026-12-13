# Problem Set 1 — Hello, World

## Problem statement (summary)
CS50x 2025, Problem Set 1 (`psets/1/world/`): print `hello, world` followed by a newline. This is the graded "Hello" problem for Week 1 — unlike the Week 1 lab (`me`), it takes no input; the output is fixed.

## Algorithmic approach
A single `printf` call writes the twelve characters and the newline to stdout. There is nothing to read, validate, or compute, so the program is a deterministic, constant-output function — which is exactly what check50 verifies (`./hello` must produce `hello, world` and exit 0).

## Complexity analysis
- **Time:** O(1) — one bounded write to stdout.
- **Space:** O(1) — a string literal in read-only memory; no allocation.

## Exact run command
```bash
cd week-01-c/psets/hello
make hello
./hello
# → hello, world
```
