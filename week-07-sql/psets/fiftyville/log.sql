-- ============================================================
-- Fiftyville detective log — Messara Guersas
-- Case: theft of the CS50 duck, 28 July 2024, Humphrey Street bakery
-- ============================================================

-- 1. Find the crime scene report for the duck theft on Humphrey Street.
SELECT day, month, year, description
FROM crime_scene_reports
WHERE year = 2024 AND month = 7 AND day = 28
  AND street = 'Humphrey Street'
  AND description LIKE '%duck%';
-- => "Theft of the CS50 duck took place at 10:15am at the Humphrey Street
--    bakery. Interviews were conducted today with three witnesses..."

-- 2. Read the interviews from that day for witness statements.
SELECT name, transcript
FROM interviews
WHERE year = 2024 AND month = 7 AND day = 28;
-- => Ruth: the thief left by car within ten minutes of the theft.
-- => Eugene: the thief was at the Leggett Street ATM that morning.
-- => Raymond: the thief made a sub-minute call asking the other person
--    to book the earliest flight out of Fiftyville the NEXT day (7/29).

-- 3. Cars that left the bakery parking lot around 10:15 (theft at 10:15;
--    Ruth said "within ten minutes"). Look for exits in that window.
SELECT hour, minute, license_plate
FROM bakery_security_logs
WHERE year = 2024 AND month = 7 AND day = 28
  AND activity = 'exit' AND hour = 10 AND minute BETWEEN 5 AND 25;
-- => candidate exit plates include 94KL13X (10:18) among others.

-- 4. Who owns each candidate plate? Join to people.
SELECT name, license_plate
FROM people
WHERE license_plate IN ('5P2BI95', '94KL13X', '6P58WS2', '4328GD8',
                         'G412CB7', 'L93JTIZ', '322W7JE', '0NTHK55');
-- => 94KL13X belongs to Bruce (the other plates belong to bystanders).

-- 5. Corroborate with the Leggett Street ATM withdrawals that morning.
SELECT p.name
FROM people p
JOIN bank_accounts ba ON ba.person_id = p.id
WHERE ba.account_number IN (
    SELECT account_number
    FROM atm_transactions
    WHERE year = 2024 AND month = 7 AND day = 28
      AND atm_location = 'Leggett Street'
);
-- => Bruce withdrew money at that ATM — matches Eugene's testimony.

-- 6. Find the thief's short phone call on 7/28 (< 60 seconds).
SELECT caller, receiver, duration
FROM phone_calls
WHERE year = 2024 AND month = 7 AND day = 28 AND duration < 60;
-- => Bruce (367) 555-5533 called (375) 555-8161 for 45 seconds.

-- 7. Who received that call?
SELECT name, phone_number
FROM people
WHERE phone_number = '(375) 555-8161';
-- => Robin. Robin has no passport on file, so Robin stayed behind:
--    the accomplice who purchased the ticket for the thief.

-- 8. The earliest flight OUT of Fiftyville on 7/29 (the day after).
SELECT f.day, f.hour, f.minute, dest.city, dest.full_name
FROM flights f
JOIN airports dest ON dest.id = f.destination_airport_id
JOIN airports org  ON org.id = f.origin_airport_id
WHERE org.city = 'Fiftyville'
  AND f.year = 2024 AND f.month = 7 AND f.day = 29
ORDER BY f.hour, f.minute
LIMIT 1;
-- => 8:20am to New York City (LaGuardia) — the earliest departure.

-- 9. Was Bruce on that flight?
SELECT p.name, p.passport_number
FROM passengers ps
JOIN flights f ON f.id = ps.flight_id
JOIN people p ON p.passport_number = ps.passport_number
WHERE f.year = 2024 AND f.month = 7 AND f.day = 29
  AND f.hour = 8 AND f.minute = 20;
-- => Bruce (passport 5773159635) is on the 8:20 flight to New York City.

-- ============================================================
-- CONCLUSION (recorded in answers.txt):
--   Thief:      Bruce
--   Escaped to: New York City (via LaGuardia, on the 8:20am flight)
--   Accomplice: Robin (took the 45-second call and bought the ticket)
-- ============================================================
