# Problem Set 6 — Hello (Python)

## Problem statement (summary)
CS50x 2025, Problem Set 6 (`psets/6/hello/`): the Week 1 "Hello" problem re-implemented in Python — prompt for a name and print `hello, <name>`.

## Algorithmic approach
`input()` reads a line (no scanf-style format parsing), and an f-string interpolates the name into the greeting. Input is inherently valid: any line is a string, so no validation loop is needed (contrast the C version, where `get_string` handles EOF).

## Complexity analysis
- **Time:** O(n) in the name's length; a single read and a single formatted write.
- **Space:** O(n) for the name string.

## Exact run command
```bash
cd week-06-python/psets/hello
python3 hello.py
```
