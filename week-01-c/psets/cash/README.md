# Problem Set 1 — Cash

## Problem statement (summary)
CS50x 2025, Problem Set 1 (`psets/1/cash/`): a cashier asks how much change is owed, **in cents**, and the program outputs the minimum number of coins with which that change can be made, assuming US coinage (quarters 25¢, dimes 10¢, nickels 5¢, pennies 1¢). The user inputs an integer like `41`; the expected output for it is `4`. Non-numeric, empty, zero, or negative input must be re-prompted.

## Algorithmic approach
Input validation is a `do/while` loop around `get_int("Change owed: ")` that repeats while `cents < 1` — `get_int` itself re-prompts on non-numeric input like `foo` or an empty line. Then a greedy algorithm — always take the largest coin that fits — provably yields the minimum coin count for US denominations, which are "canonical". Four `while` loops drain quarters, dimes, nickels, and pennies in that order, counting coins.

## Complexity analysis
- **Time:** O(1) — for change under $1 the loop bodies execute at most 3+2+1+4 = 10 times; even for arbitrarily large cents the count is bounded by cents/25 + 2 + 1 + 4.
- **Space:** O(1).

## Exact run command
```bash
cd week-01-c/psets/cash
make cash
./cash
```
Input `41` → `4`; input `25` → `1`; input `2300` → `92`; input `foo`, `""`, `-1`, or `0` re-prompts.
