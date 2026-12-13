# Seeds companion.db with two demo users and a realistic set of practice
# problems (the same data the repo README screenshots describe).
# Run:  python3 seed.py   (idempotent: wipes and recreates the tables)

import sqlite3

from werkzeug.security import generate_password_hash

USERS = [
    ("messara", "guersas2025"),
    ("demo", "demo1234"),
]

# (week, title, language, minutes, difficulty, notes, solved)
PROBLEMS = [
    ("00", "Star Catch - broadcast + score variable", "Scratch", 45, 2, "First project; the forever-loop took a while to click.", 1),
    ("01", "Mario more comfortable (C)", "C", 60, 3, "Nested loops; padding formula (height - i).", 1),
    ("01", "Credit - Luhn practice", "C", 75, 4, "Doubled-digit sums: sum(divmod(d*2,10)) in my head was wrong twice.", 1),
    ("02", "Substitution - key validation", "C", 50, 3, "bool seen[26] occupancy array for duplicate detection.", 1),
    ("02", "Readability - Coleman-Liau", "C", 35, 2, "Clamps: Before Grade 1 / Grade 16+.", 1),
    ("03", "Tideman - lock_pairs cycle check", "C", 120, 5, "Hardest pset so far; DFS reachability before each lock.", 1),
    ("03", "Plurality - ties print both winners", "C", 30, 2, "Two-pass max then print-all-at-max.", 1),
    ("04", "Recover - JPEG signature state machine", "C", 90, 4, "ff d8 ff e0 high-nibble check; 50/50 hashes matched.", 1),
    ("04", "Filter more - Sobel edges", "C", 100, 5, "sqrt(gx^2+gy^2) per channel; out-of-bounds = black.", 1),
    ("05", "Speller - 65536-bucket hash table", "C", 110, 4, "djb2 hash; valgrind clean after fixing unload order.", 1),
    ("05", "Inheritance - post-order free", "C", 40, 3, "free parents before the node.", 1),
    ("06", "DNA - STR longest run", "Python", 70, 4, "Scan positions, jump by STR length inside a run.", 1),
    ("06", "Mario less (Python)", "Python", 20, 1, "try/except ValueError re-prompt loop.", 1),
    ("07", "Songs lab - 8 queries", "SQL", 40, 2, "AVG(energy) = 0.65906; Post Malone via subquery on artists.", 1),
    ("07", "Fiftyville - full investigation", "SQL", 95, 5, "Bruce -> New York City; accomplice Robin; 45-second call.", 1),
    ("08", "Homepage - contact form validation", "JS", 55, 3, "Regex email check; aria-live for the hints.", 1),
    ("08", "Trivia - three question types", "JS", 35, 2, "data-answer attributes drive the checker.", 1),
    ("09", "Finance - portfolio valuation", "Flask", 130, 5, "Single purchases ledger with signed shares.", 1),
    ("09", "Birthdays - POST validation", "Flask", 30, 2, "flash + redirect; parameterized INSERT.", 1),
    ("10", "Cybersecurity notes - CIA triad", "Notes", 25, 1, "Confidentiality/Integrity/Availability framing.", 1),
    ("06", "Cash (Python) - rounding trap", "Python", 25, 3, "round(0.41*100)=41 exactly; float drift otherwise.", 0),
    ("04", "Volume - header copy", "C", 15, 1, "44-byte header, int16 samples.", 1),
]


def main():
    con = sqlite3.connect("companion.db")
    con.executescript(open("schema.sql", encoding="utf-8").read())
    con.execute("DELETE FROM problems")
    con.execute("DELETE FROM users")
    for username, password in USERS:
        con.execute("INSERT INTO users (username, hash) VALUES (?, ?)",
                    (username, generate_password_hash(password)))
    messara_id = con.execute(
        "SELECT id FROM users WHERE username = 'messara'").fetchone()[0]
    for week, title, language, minutes, difficulty, notes, solved in PROBLEMS:
        con.execute(
            "INSERT INTO problems (user_id, week, title, language, minutes,"
            " difficulty, notes, solved) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (messara_id, week, title, language, minutes, difficulty, notes, solved))
    con.commit()
    n = con.execute("SELECT COUNT(*) FROM problems").fetchone()[0]
    print(f"seeded: {len(USERS)} users, {n} problems")
    con.close()


if __name__ == "__main__":
    main()
