# Problem Set 3 — Plurality

## Problem statement (summary)
CS50x 2025, Problem Set 3 (`psets/3/plurality/`): simulate a plurality (first-past-the-post) election. Candidates are passed as command-line arguments (`./plurality Alice Bob Charlie`), voters type a name, and the program counts votes; at the end it prints the winner — printing every candidate who shares the top total. Invalid names (not on the ballot) print `Invalid vote.` and are skipped.

## Algorithmic approach
Built on CS50's distribution code. `vote(name)` linearly scans the candidate array with `strcmp`; a match increments that candidate's count and returns true, otherwise the ballot is invalid. `print_winner` first computes the maximum vote total, then prints every candidate at that maximum — the O(n) two-pass pattern handles ties without sorting.

## Complexity analysis
- **Time:** O(V·C + C²) worst case — V voters × C candidates for name lookup (C ≤ 9), plus two C-passes for the result. With the lab's limits (C ≤ 9, V arbitrary) this is trivial.
- **Space:** O(C) — the fixed candidate array.

## Exact run command
```bash
cd week-03-algorithms/psets/plurality
make plurality
./plurality Alice Bob Charlie
# Number of voters: 5, then cast votes; winners printed at the end
```
