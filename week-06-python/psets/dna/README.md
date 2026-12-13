# Problem Set 6 — DNA (Python)

## Problem statement (summary)
CS50x 2025 (`psets/6/dna/`): given a DNA sequence file and a CSV of individuals' STR counts, identify who the sequence belongs to (or print `No match`). The CSV's columns (beyond `name`) are the STRs to count; the large database adds more STRs and more people.

## Algorithmic approach
`csv.DictReader` loads the database; the STR list is derived from the field names (`everything except "name"`), so the same code handles small (3 STRs) and large (8 STRs) databases. For each STR, `longest_match` scans the sequence: at each position where the STR begins, it counts the consecutive tandem run (advancing by the STR length), tracking the maximum. A person matches when every STR count equals the database's value for that person (dict comprehension + `all()`).

## Complexity analysis
- **Time:** O(S · P) worst case for the scan (S = sequence length, P = number of STRs) — each failed position advances by 1; the run counter jumps by the STR length. Matching is O(N · P) over N people.
- **Space:** O(S + N·P).

## Verification
All 24 provided sequences (4 small + 20 large) identify correctly, including the intentional `No match` cases (2, 3, 13, 16, 18, 20).

## Exact run command
```bash
cd week-06-python/psets/dna
python3 dna.py databases/small.csv sequences/1.txt   # → Bob
python3 dna.py databases/large.csv sequences/5.txt   # → Lavender
```
