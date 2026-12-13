# Problem Set 2 — Substitution

## Problem statement (summary)
CS50x 2025, Problem Set 2 (`psets/2/substitution/`): implement a substitution cipher. `./substitution KEY` takes a 26-letter key in which each letter of the alphabet is mapped to the key letter at that position (e.g. with `ZYXWVUTSRQPONMLKJIHGFEDCBA`, `A`→`Z`). Case is preserved; non-letters pass through. The program must reject keys of wrong length, non-alphabetic keys, and keys with repeated letters, exiting 1 with an error message; bad argument counts print a usage line.

## Algorithmic approach
Validation is a three-stage gate: `argc == 2`; `strlen(key) == 26` and all alphabetic; and a `bool seen[26]` occupancy array that detects duplicates in the same pass (mark `key[i]` lowercased minus `'a'`; a repeated mark fails). Encryption looks each plaintext letter up by index — `key[c - 'A']` for uppercase, `key[c - 'a']` lowercased for lowercase — preserving case by upper/lower-casing the mapped output. Non-alphabetic characters print unchanged.

## Complexity analysis
- **Time:** O(26 + n) — constant-time key validation plus a linear pass over the plaintext.
- **Space:** O(1) — a 26-bool occupancy array; no dynamic allocation.

## Exact run command
```bash
cd week-02-arrays/psets/substitution
make substitution
./substitution ZYXWVUTSRQPONMLKJIHGFEDCBA   # A → Z
./substitution NJQSUYBRXMOPFTHZVAWCGILKED   # ABC → NJQ
./substitution ABC                           # rejected: repeated characters (A and B map... exits 1)
```
