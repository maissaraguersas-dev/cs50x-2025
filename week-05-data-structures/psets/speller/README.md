# Problem Set 5 — Speller

## Problem statement (summary)
CS50x 2025, Problem Set 5 (`psets/5/speller/`): implement a spell-checker's dictionary in `dictionary.c` — `load`, `hash`, `check`, `size`, and `unload` — as a hash table (the spec requires a hash table; the choice of hash function and bucket count is yours). The provided `speller.c` driver compares any text against any dictionary and prints misspelled words plus timing. Must be valgrind-clean (no leaks, no invalid accesses).

## Algorithmic approach
A hash table with **N = 65536 buckets** and a djb2-style hash (`h = h*33 ^ c`, lowercased) which spreads 143k words to ~2.2 per bucket. `load` reads words with `fscanf("%45s")`, lowercases once at load time (so `check` compares lowercase-to-lowercase), prepends each node to its bucket list, and counts words for O(1) `size`. `check` lowercases the query word, hashes, and walks the chain with `strcmp`. `unload` walks every bucket freeing nodes with the classic `next`-before-`free` pattern.

## Complexity analysis
- **load:** O(W) expected — each of W words does one hash + one list prepend.
- **check:** O(1) expected — average chain length 143091/65536 ≈ 2.2.
- **size:** O(1) (counter maintained at load time).
- **unload:** O(W + N) — every node freed exactly once.
- Measured with `large` (143,091 words): load 0.03s, check 0.01s on lalaland.txt, total 0.04s.

## Verification
All 28 provided texts produce misspelled-word sets identical to the official `keys/` files; valgrind reports no leaks on the full `large` run.

## Exact run command
```bash
cd week-05-data-structures/psets/speller
make
./speller dictionaries/large texts/lalaland.txt
```
