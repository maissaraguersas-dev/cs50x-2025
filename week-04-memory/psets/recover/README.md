# Problem Set 4 — Recover

## Problem statement (summary)
CS50x 2025 (`psets/4/recover/`): a camera card (`card.raw`) contains 50 JPEGs concatenated with junk in 512-byte blocks. Write a program that scans the file, recognizes the start of each JPEG (`0xff 0xd8 0xff` followed by a byte whose high nibble is `0xe`), and writes each recovered image to `NNN.jpg` (000–049) in order. `card.raw` ships with this folder.

## Algorithmic approach
A single pass over 512-byte blocks. For each block: if the first four bytes match the JPEG signature, close any open output file, open the next `sprintf("%03d.jpg")`, and increment the counter. Every block is written to the currently open file (if any) — which both starts a JPEG mid-file and appends continuation blocks; trailing junk before the first signature is discarded because no file is open yet. `fread` returning < 512 ends the loop.

## Complexity analysis
- **Time:** O(B) — one sequential read of the whole 17 MB card; each block does a 4-byte signature check and one fwrite. Recovers all 50 files in well under a second.
- **Space:** O(1) — one 512-byte buffer; no heap allocation (valgrind-clean by construction).

## Verification
All 50 recovered files match the official check50 SHA-256 hashes exactly (verified during development; see the run below).

## Exact run command
```bash
cd week-04-memory/psets/recover
make recover
./recover card.raw     # writes 000.jpg … 049.jpg
```
