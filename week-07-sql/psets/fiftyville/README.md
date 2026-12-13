# Problem Set 7 — Fiftyville

## Problem statement (summary)
CS50x 2025, Problem Set 7 (`psets/7/fiftyville/`): the CS50 duck was stolen on July 28, 2024 at the Humphrey Street bakery in Fiftyville. Using only SQL queries against `fiftyville.db`, identify (a) the thief, (b) the city they escaped to, and (c) the accomplice who helped them escape — keeping a full detective log (`log.sql`) with comments explaining each query, then recording the three answers in `answers.txt` in the file's exact fill-in format.

## Detective log (narrative)
1. **Crime scene report** (28 July 2024, Humphrey Street, "duck"): theft at 10:15am at the bakery; three witnesses were interviewed.
2. **Interviews**: Ruth saw the thief drive away within ten minutes; Eugene saw the thief at the Leggett Street ATM that morning; Raymond heard the thief make a sub-one-minute call asking the other person to buy a ticket for the earliest flight out of Fiftyville the next day.
3. **Bakery security log**: cars exiting the lot 10:05–10:25 — the plate `94KL13X` (exit 10:18) belongs to **Bruce**.
4. **ATM transactions** at Leggett Street on 7/28: Bruce's bank account made a withdrawal there — corroborating Eugene.
5. **Phone calls** under 60s on 7/28: Bruce (367) 555-5533 → (375) 555-8161, a 45-second call; that number belongs to **Robin**, who has no passport on file (so Robin stayed behind as the accomplice and bought the ticket).
6. **Flights out of Fiftyville on 7/29**: the earliest departure is 8:20am to **New York City** (LaGuardia).
7. **Passengers** on that flight include Bruce (passport 5773159635) — the thief escaped to New York.

Conclusion (verified against the official check): **Thief: Bruce. Escaped to: New York City. Accomplice: Robin.**

## Complexity analysis
Each investigative query is a filter or join over the small tables (people, interviews, flights, phone_calls, bakery_security_logs); all run in milliseconds. The investigation is a sequence of hypothesis tests — each query eliminates suspects until exactly one culprit remains.

## Exact run command
```bash
cd week-07-sql/psets/fiftyville
sqlite3 fiftyville.db < log.sql   # replay the investigation
```
