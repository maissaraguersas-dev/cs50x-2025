# Problem Set 2 — Caesar

## Problem statement (summary)
CS50x 2025, Problem Set 2 (`psets/2/caesar/`): implement Caesar's cipher. `./caesar k` takes a non-negative numeric key `k` as a command-line argument, prompts for plaintext, and prints the ciphertext with each letter shifted `k` places, wrapping around the alphabet, preserving case, and passing punctuation/spaces through unchanged. Missing, non-numeric, or extra arguments must be rejected with `Usage: ./caesar key` and exit code 1.

## Algorithmic approach
Argument validation runs before anything else: `argc != 2`, or any non-digit in `argv[1]`, prints the usage line and returns 1. `atoi` converts the (possibly huge) key, which is then reduced modulo 26 — a shift of 65 is identical to a shift of 13. The cipher loop applies `'A' + (c - 'A' + key) % 26` to uppercase letters and the lowercase equivalent to lowercase letters; all other bytes print unchanged. Output is `ciphertext: <shifted>` on one line.

## Complexity analysis
- **Time:** O(n) over plaintext length n; each character is classified and transformed in O(1).
- **Space:** O(1) — no allocation; characters stream straight to stdout.

## Exact run command
```bash
cd week-02-arrays/psets/caesar
make caesar
./caesar 1        # then type: a        → ciphertext: b
./caesar 12       # "world, say hello!" → ciphertext: iadxp, emk tqxxa!
./caesar 2x       # exit code 1, usage message
```
