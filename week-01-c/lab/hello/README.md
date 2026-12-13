# Week 1 Lab — Hello, It's Me (C)

## Problem statement (summary)
CS50x 2025, Week 1 lab ("Hello, It's Me", `psets/1/me/`): write a program in C that asks the user for their name and then prints `hello, <name>` followed by a newline. The program must compile with `make` using CS50's flags and respond correctly for any name, including `Mario`, `Peach`, and `Bowser` in the official checks.

## Algorithmic approach
The program is a two-step pipeline: read then echo. `get_string` (from the CS50 library) blocks until the user types a non-empty line, and it re-prompts automatically on EOF or non-text input, which covers all edge cases the lab cares about. The greeting is produced with a single `printf` call that formats the stored string and appends `\n`, so the output always ends with a newline as the check requires.

## Complexity analysis
- **Time:** O(n) where n is the length of the name — one pass to read, one pass to print. The program is I/O bound; there is no computation to optimize.
- **Space:** O(n) for the name buffer, managed by the CS50 library.

## Exact run command
```bash
cd week-01-c/lab/hello
make hello
./hello
```
Example: input `Messara` produces `hello, Messara`.
