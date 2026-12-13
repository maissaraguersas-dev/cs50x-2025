# Problem Set 3 — Tideman

## Problem statement (summary)
CS50x 2025, Problem Set 3 (`psets/3/tideman/`): implement the Tideman (ranked pairs) voting system. Voters rank candidates; for every pair of candidates, the head-to-head winner is recorded. Pairs are sorted by victory margin, then "locked" into a graph one at a time — skipping any lock that would create a cycle. Finally, the "source" of the graph (the candidate with no incoming edges) is the winner.

## Algorithmic approach
Built on CS50's distribution code. `vote` maps a ballot name to an index in `ranks[rank]`. `record_preferences` adds 1 to `preferences[ranks[i]][ranks[j]]` for every i<j — every higher-ranked candidate is preferred over every lower one. `add_pairs` walks all i<j pairs and records the non-tied ones. `sort_pairs` selection-sorts pairs by `preferences[winner][loser]` (margin) descending. `lock_pairs` adds each edge unless it would close a cycle; the check (`creates_cycle`) rejects an edge when the loser already (transitively) dominates the winner, or when any candidate locked over the winner would extend a path back — guaranteeing acyclicity, so a source always exists. `print_winner` prints every candidate with no incoming locked edges.

## Complexity analysis
- **Time:** O(V·C²) to build preferences + O(C² log C²) for the pair sort + O(P·C) for locking (P ≤ C(C−1)/2 ≤ 36, each lock checked against C edges) + O(C²) for the winner scan. With C ≤ 9 this is microseconds.
- **Space:** O(C²) — the `preferences` and `locked` matrices (81 bools/int each at MAX=9).

## Exact run command
```bash
cd week-03-algorithms/psets/tideman
make tideman
./tideman Alice Bob Charlie
# Number of voters: 3, then rank candidates for each voter
```
