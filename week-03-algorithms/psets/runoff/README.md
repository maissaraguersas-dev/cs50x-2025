# Problem Set 3 — Runoff

## Problem statement (summary)
CS50x 2025, Problem Set 3 (`psets/3/runoff/`): simulate a runoff (instant-runoff) election. Each voter ranks all candidates; the program tabulates first-preference votes among remaining candidates. If someone holds a majority (> half of voters), they win; otherwise the candidate(s) with the fewest votes are eliminated, votes re-transfer to the next remaining preference, and the process repeats. If all remaining candidates tie, all of them are printed as winners.

## Algorithmic approach
Implemented inside CS50's distribution skeleton: `vote` maps a ballot name to a candidate index and records it in `preferences[voter][rank]`; `tabulate` walks each voter's ranked list and credits their highest-ranked non-eliminated candidate (break at first); `print_winner` reports a winner when votes > voter_count/2; `find_min` scans for the smallest vote total among remaining candidates; `is_tie(min)` checks that every remaining candidate has exactly `min` votes; `eliminate(min)` marks all candidates at the minimum as eliminated. The main loop (given) re-tabulates after each elimination round.

## Complexity analysis
- **Time:** worst case O(R·V·C) where R ≤ C is the number of runoff rounds — each round tabulates all voters (each scanning up to C ranks) and runs several C-passes. With C ≤ 9 and V ≤ 100, bounded by ~100·81 comparisons per round.
- **Space:** O(V·C) — the `preferences` matrix is a fixed 100×9 array in the distro code.

## Exact run command
```bash
cd week-03-algorithms/psets/runoff
make runoff
./runoff Alice Bob Charlie
# Number of voters: 3, then rank candidates for each voter
```
