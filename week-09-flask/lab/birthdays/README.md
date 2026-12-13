# Week 9 Lab — Birthdays

## Problem statement (summary)
CS50x 2025, Week 9 lab (`psets/9/birthdays/`): complete the provided Flask app so the homepage lists every birthday stored in `birthdays.db` and a form inserts a new birthday (name, month, day), with validation that rejects bad input and re-renders the list.

## Algorithmic approach
One route handles both methods: GET queries `SELECT * FROM birthdays ORDER BY month, day` and renders the table; POST validates (non-empty name; month an integer in 1–12; day an integer in 1–31), flashes an error and re-renders on failure, or runs a parameterized `INSERT INTO birthdays (name, month, day) VALUES (?, ?, ?)` and redirects on success. Every SQL statement is parameterized — user input never touches the query string.

## Complexity analysis
- **Time:** O(n) to render n rows; each insert is O(1) (SQLite appends; the ordered read sorts at query time).
- **Space:** O(n) for the row list passed to the template.

## Exact run command
```bash
cd week-09-flask/lab/birthdays
python3 app.py      # open http://127.0.0.1:5000
```
Try: name `Draco`, month `6`, day `5` → row appears; month `13` → “Invalid month (1-12)” flash.
