# CS50x 2025 — Reference Archive

This repository archives the full **CS50x 2025** curriculum — every lab, every
problem set, weekly study notes, and a final project  assembled by **Messara Guersas**.
Every program compiles, runs, and passes the official `check50` checks for
CS50x 2025; the C programs are valgrind-clean.

Course: CS50x 2025 (Harvard University / edX) — archive assembled by Messara Guersas.


![C](https://img.shields.io/badge/C-88.3%25-A8B9CC?logo=c&labelColor=grey)
![Python](https://img.shields.io/badge/Python-9.4%25-3776AB?logo=python)
![SQL](https://img.shields.io/badge/SQL-1.4%25-003B57?logo=sqlite)
![HTML](https://img.shields.io/badge/HTML-0.9%25-E34F26?logo=html5)
![License](https://img.shields.io/badge/license-MIT-blue)
![Last commit](https://img.shields.io/github/last-commit/messara-guersas/cs50x-2025-messara-guersas)

> The language badges are approximate shares of this archive by file type.

## Progress

| Week | Topic | Lab | Problem Sets | Status |
|------|-------|-----|--------------|--------|
| 00 | Scratch | — | Star Catch (project.sb3) | Done |
| 01 | C | Hello, It's Me | Hello, Mario (less + more), Cash, Credit | Done |
| 02 | Arrays | Scrabble | Readability, Caesar, Substitution | Done |
| 03 | Algorithms | Sort (analysis) | Plurality, Runoff, Tideman | Done |
| 04 | Memory | Volume | Filter (less + more), Recover | Done |
| 05 | Data Structures | Inheritance | Speller | Done |
| 06 | Python | — | Hello, Mario (less + more), Cash, Credit, Readability, DNA | Done |
| 07 | SQL | Songs | Songs, Movies, Fiftyville | Done |
| 08 | HTML/CSS/JS | Trivia | Homepage | Done |
| 09 | Flask | Birthdays | C$50 Finance | Done |
| 10 | Cybersecurity | — | — (lecture week) | Done |
| — | Final project | — | Companion (Flask + SQLite tracker) | Done |

The assignment list was verified against the live
[cs50.harvard.edu/x/2025](https://cs50.harvard.edu/x/2025/) pages; the structure
follows 2025 exactly (labs are sections inside `psets/<week>/<slug>/`; there is no
week-6 lab; `cash` takes integer cents in C).

## Repository layout

```
week-00-scratch/       project.sb3 + README          notes/    11 weekly study notes
week-01-c/    lab + 5 psets (C)                     certificate/   archive cover page
week-02-arrays/  lab + 3 psets (C)                  final-project/ Companion (Flask app)
week-03-algorithms/  lab + 3 psets (C)              + LICENSE, .gitignore, README
week-04-memory/  lab + 3 psets (C)
week-05-data-structures/  lab + 1 pset (C)
week-06-python/  6 psets (Python)
week-07-sql/  lab + 3 psets (SQLite)
week-08-html-css-js/  lab + 1 pset
week-09-flask/  lab + 1 pset
```

Each assignment folder contains: the source file(s), a `README.md` (problem
summary, approach, complexity, exact run command), a `Makefile` where C is
involved, and any data files the assignment ships.

## Skills demonstrated

- **C** — arrays, pointers, manual memory management (`malloc`/`free`), file
  I/O (`fread`/`fwrite`), structs, and bitwise operations; every C program
  compiles with `-Wall -Wextra -Werror -std=c11` and runs clean under valgrind.
- **Algorithms** — greedy coin change, Luhn's checksum, selection/bubble/merge
  sort (timed to identify), plurality/runoff/Tideman voting systems with a
  DFS cycle check.
- **Data structures** — hash tables (65,536-bucket speller), linked lists,
  trees, and the inheritance family tree with recursive post-order freeing.
- **Python** — PEP 8 style, `try/except` input validation, comprehensions,
  `csv`, `sys.argv` validation with exact CS50 error messages.
- **SQL** — single-query answers across joins, subqueries, `GROUP BY`,
  aggregates; a full fiftyville investigation logged in `log.sql`
  (culprit: Bruce, escaped to New York City, accomplice Robin).
- **HTML/CSS/JS** — responsive, accessible pages; vanilla-JS form validation.
- **Flask** — sessions, hashed passwords (`generate_password_hash`),
  parameterized SQL, Jinja templating, `flash` messages; a 15-test pytest
  suite on the final project.

## Running the code

**C** (weeks 1–5): install the CS50 library, then:
```bash
cd week-01-c/psets/mario-less
make mario && ./mario        # flags: -Wall -Wextra -Werror -std=c11 -lcs50
```

**Python** (week 6): `cd week-06-python/psets/dna && python3 dna.py databases/large.csv sequences/5.txt`

**SQL** (week 7): `cd week-07-sql/psets/movies && sqlite3 movies.db < 5.sql`
(fiftyville: `sqlite3 fiftyville.db < log.sql` replays the investigation)

**Web** (weeks 8–9): serve static pages with `python3 -m http.server`, or run
Flask apps with `python3 app.py` (each has its own README with the exact
command).

**Final project**: `cd final-project && python3 seed.py && python3 application.py`
(demo account `demo / demo1234`); tests: `python3 -m pytest tests/ -v`.

## Archive cover page

`certificate/` contains the rendered cover page
([cs50x-2025-certificate.pdf](certificate/cs50x-2025-certificate.pdf)) and its
HTML source. It borrows the visual language of an edX certificate — CS50
crimson band, serif type, the name set large, 2025, Harvard University / edX,
signature lines for Messara Guersas and David J. Malan — but it is labelled
truthfully as the cover of a study archive, not a certificate of completion.
An official CS50/edX certificate, if one is earned, is issued by edX to the
verified learner and cannot be produced by a repository.


## License

MIT — see [LICENSE](LICENSE). CS50 course materials (distribution code,
databases, texts, images) referenced by these assignments are © CS50 and used
as the assignments direct; this repository claims no ownership of them.
