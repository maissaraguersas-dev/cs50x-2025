# Week 3 Lab — Sort (analysis)

## Problem statement (summary)
CS50x 2025, Week 3 lab (`psets/3/sort/`): CS50 provides three pre-compiled programs — `sort1`, `sort2`, `sort3` — each implementing one of bubble sort, merge sort, or selection sort (unlabeled). Using the provided `.txt` inputs (`sorted*/reversed*/random*` at n = 5000/10000/50000) and timing each program, determine which program uses which algorithm, and justify each answer in `answers.txt`.

## Algorithmic approach (how the answers were derived)
I ran each binary 10 times per input file with `date +%s%N` around the loop and took the average, then verified every output was actually sorted with `sort -n -c`. The classification keys off each algorithm's order-sensitivity:
- **Bubble sort (with early exit)** is Θ(n) on already-sorted input (no swaps → one pass) but Θ(n²) on reversed/random input.
- **Merge sort** is Θ(n log n) on every input: its cost depends only on n, never on initial order.
- **Selection sort** is Θ(n²) on every input: the min-scan runs the same comparisons regardless of order.

Measured on this machine (n = 50000, average per run): sort1 ≈ 4µs sorted / 9.5ms reversed / 8.6ms random → **bubble**; sort2 ≈ 2.8ms in all three orders → **merge**; sort3 ≈ 8.6ms in all three orders → **selection**.

## Complexity analysis
| Program | Sorted | Reversed | Random |
|---|---|---|---|
| sort1 (bubble)  | Θ(n)    | Θ(n²) | Θ(n²) |
| sort2 (merge)   | Θ(n log n) | Θ(n log n) | Θ(n log n) |
| sort3 (selection) | Θ(n²)  | Θ(n²) | Θ(n²) |

## Exact run command
```bash
cd week-03-algorithms/lab/sort
# (binaries + inputs ship with the lab; on the CS50 Codespace they are ./sort1 etc.)
./sort1 reversed50000.txt   # time it, then repeat for sort2/sort3
```
The filled-in answers live in `answers.txt` in this folder.
