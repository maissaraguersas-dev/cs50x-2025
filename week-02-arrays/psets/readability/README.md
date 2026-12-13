# Problem Set 2 — Readability

## Problem statement (summary)
CS50x 2025, Problem Set 2 (`psets/2/readability/`): read a line of text and compute its grade level with the Coleman-Liau index, `index = 0.0588·L − 0.296·S − 15.8`, where L is the average number of letters per 100 words and S the average number of sentences per 100 words. Sentences end at `.`, `!`, or `?`. Print `Grade X` for 1 ≤ X ≤ 15, `Before Grade 1` below 1, and `Grade 16+` above 15.

## Algorithmic approach
Three counting helpers scan the text once each: `count_letters` (alphabetic characters), `count_words` (spaces + 1 — any non-empty line has at least one word), and `count_sentences` (`.`, `!`, `?` terminals). The counts feed the Coleman-Liau formula with float math; the result is rounded to the nearest integer and clamped into the three output bands. Single-pass counting keeps the logic simple and deterministic for check50's fixed samples.

## Complexity analysis
- **Time:** O(n) — three linear scans of an n-character text (still one pass conceptually; 3n operations).
- **Space:** O(1) beyond the input string.

## Exact run command
```bash
cd week-02-arrays/psets/readability
make readability
./readability
```
`Text: In my younger and more vulnerable years...` → `Grade 7`; `One fish. Two fish.` → `Before Grade 1` is produced by very short text; `Alice ... "without pictures or conversation?"` → `Grade 8` per the official checks.
