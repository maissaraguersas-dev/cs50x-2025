# Final Project — Companion (a CS50x practice tracker)

## What it is
A multi-user Flask + SQLite web app for logging every practice problem you
solve in CS50x: week, language, minutes spent, difficulty (1-5), notes, and
solved status — with a dashboard grouped by week, per-problem detail pages,
toggle/delete actions, and an aggregate statistics page (per-week totals,
minutes by language, average difficulty).

## Features
- Accounts with salted-hashed passwords (`werkzeug.generate_password_hash`)
  and session login (`/login`, `/logout`, `/register`).
- Server-side validation on every form: weeks restricted to 00-10, minutes
  1..1440, difficulty 1..5, mandatory title/language.
- Ownership checks: every problem query is scoped to `user_id`, so one user
  can never read or mutate another's rows (see `test_problem_detail_isolation`).
- Parameterized SQL everywhere; no string interpolation into queries.
- Progressive-enhancement JS: confirm-before-delete, live difficulty
  readout, minutes sanity hints. The app fully works with JS disabled.
- `/health` endpoint returning JSON for uptime checks.

## Schema
Two tables (`schema.sql`): `users(id, username UNIQUE, hash, created_at)` and
`problems(id, user_id -> users.id ON DELETE CASCADE, week, title, language,
minutes, difficulty, notes, solved, created_at)` with indexes on user, week,
and solved.

## Run it
```bash
cd final-project
python3 -m pip install -r requirements.txt
python3 seed.py          # creates companion.db with demo data
python3 application.py   # http://127.0.0.1:5000  (demo / demo1234)
```

## Tests
```bash
python3 -m pytest tests/ -v     # 14 tests
```
Covers: health, landing, login (wrong/right password), index grouping,
stats auth-gating and content, all validation branches, successful log,
password hashing, toggle, delete, ownership isolation, duplicate register.

## Design notes
The single-table `problems` ledger keeps one source of truth (the lesson of
Week 9's finance app); statistics are derived by aggregation rather than
stored, so they can never disagree with the log rows.
