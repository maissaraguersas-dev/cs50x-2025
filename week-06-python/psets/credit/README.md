# Problem Set 6 — Credit (Python)

## Problem statement (summary)
CS50x 2025 (`psets/6/credit/`): Luhn validation and AMEX/MASTERCARD/VISA/INVALID identification in Python, with re-prompting on non-numeric input.

## Algorithmic approach
`str.isdigit()` gates the input loop. Luhn: from the second-to-last digit backwards, double every other digit and add `sum(divmod(d*2, 10))` (the digit-sum of a possibly two-digit product); add the untouched digits; require total % 10 == 0. Leading digits and length then classify the card; the chain order (AMEX → MASTERCARD → VISA → INVALID) mirrors the C version.

## Complexity analysis
- **Time:** O(d) — one pass over d ≤ 19 digits.
- **Space:** O(d) for the string and digit list.

## Exact run command
```bash
cd week-06-python/psets/credit
python3 credit.py
```
