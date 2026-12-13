# Week 2 Lab — Scrabble

## Problem statement (summary)
CS50x 2025, Week 2 lab (`psets/2/scrabble/`): two players each enter a word; the program computes each word's Scrabble score using the official letter values (`a`=1, `b`=3, `c`=3, `d`=2 … `z`=10), case-insensitively, ignoring punctuation and other non-letters, and prints `Player 1 wins!`, `Player 2 wins!`, or `Tie!`.

## Algorithmic approach
Each word is scored by a single pass (`compute_score`): for every character that `isalpha`, the program adds `POINTS[lower(c) - 'a']` from a 26-entry constant lookup table. Non-letters contribute nothing, so `Punctuation!?!?` scores the same as `Punctuation`. After both scores are computed, a three-way comparison prints the verdict. The lookup table makes scoring O(1) per character with no branching on letter identity.

## Complexity analysis
- **Time:** O(n₁ + n₂) for words of length n₁ and n₂ — one linear scan per word, plus constant-time comparisons.
- **Space:** O(1) beyond the input buffers (a fixed 26-int table and two ints).

## Exact run command
```bash
cd week-02-arrays/lab/scrabble
make scrabble
./scrabble
```
`LETTERCASE` vs `lettercase` → `Tie!`; `pig` vs `dog` → `Player 1 wins!` (5 vs 5 is a tie; use `COMPUTER` vs `science` → `Player 1 wins!`).
