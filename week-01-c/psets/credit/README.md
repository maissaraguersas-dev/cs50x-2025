# Problem Set 1 — Credit

## Problem statement (summary)
CS50x 2025, Problem Set 1 (`psets/1/credit/`): read a (possibly long) credit-card number and decide whether it is a valid **AMEX**, **MASTERCARD**, or **VISA** card, or **INVALID**. Validity is determined by (a) Luhn's checksum, (b) the correct number of digits, and (c) the correct leading digits: AMEX 15 digits starting 34/37; MASTERCARD 16 digits starting 51–55; VISA 13 or 16 digits starting 4.

## Algorithmic approach
The card number is stored in a `long` via `get_long`, which re-prompts on non-numeric input — the spec's only edge case. `num_digits` counts decimal digits; `digit_at(card, p)` extracts the digit p places from the right by repeated division. Luhn's algorithm: starting from the second-to-last digit, double every other digit, add the digits of those products (a doubled 9 becomes 18 → 1+8), add the remaining untouched digits, and require the total mod 10 == 0. The final `if/else` chain tests checksum + length + leading digits in decreasing specificity and prints exactly one of the four strings. Invalid checksums always print `INVALID`.

## Complexity analysis
- **Time:** O(d²) in the number of digits d (d ≤ 19 for a long): each `digit_at` is O(p), called O(d) times → worst case ~19·19 = 361 divisions. Effectively constant.
- **Space:** O(1) — a handful of scalars; no heap allocation (valgrind-clean by construction).

## Exact run command
```bash
cd week-01-c/psets/credit
make credit
./credit
```
`4003600000000014` → `VISA`; `378282246310005` → `AMEX`; `6176292929` → `INVALID` (fails Luhn).
