# Problem Set 9 - C$50 Finance

## Problem statement (summary)
CS50x 2025, Problem Set 9 (`psets/9/finance/`): a stock-trading web app in Flask - user registration with hashed passwords, login sessions, a portfolio page valued at live quote prices, buy, sell, quote lookup, and transaction history, backed by SQLite and the provided `helpers.py` (`login_required`, `apology`, `usd`, `lookup`).

## Algorithmic approach
Sessions gate every private route via `@login_required`. Registration hashes passwords with `generate_password_hash`; login verifies with `check_password_hash`. Buy/sell update the user's cash and append a row to a single `purchases` ledger (sells insert negative shares), so portfolio and history are both derived with `SUM(shares) GROUP BY symbol` - no separate holdings table to keep in sync. Every SQL statement is parameterized.

## Complexity analysis
- Portfolio/history: O(n) in the user's transaction count.
- Each buy/sell: O(1) amortized (one UPDATE + one INSERT).

## Exact run command
```bash
cd week-09-flask/psets/finance
python3 -m pip install -r requirements.txt
python3 app.py      # http://127.0.0.1:5000
```
