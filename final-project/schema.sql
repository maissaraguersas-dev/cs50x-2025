-- Companion schema - CS50x 2025 final project
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    username   TEXT    NOT NULL UNIQUE,
    hash       TEXT    NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS problems (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id    INTEGER NOT NULL,
    week       TEXT    NOT NULL,          -- '00'..'10'
    title      TEXT    NOT NULL,
    language   TEXT    NOT NULL,
    minutes    INTEGER NOT NULL,
    difficulty INTEGER NOT NULL DEFAULT 3, -- 1..5
    notes      TEXT    NOT NULL DEFAULT '',
    solved     INTEGER NOT NULL DEFAULT 0, -- boolean
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_problems_user   ON problems(user_id);
CREATE INDEX IF NOT EXISTS idx_problems_week   ON problems(week);
CREATE INDEX IF NOT EXISTS idx_problems_solved ON problems(solved);
