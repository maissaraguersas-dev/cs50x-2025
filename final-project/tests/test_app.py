# Tests for Companion (CS50x final project).
# Run:  python3 -m pytest tests/ -v
# Each test gets a fresh temp database: the fixture points application.DATABASE
# at tmp_path, then reloads the module so its module-level constant picks the
# new path up, and seeds one user (hashed password) plus two problems.

import importlib
import os
import sys

import pytest
from werkzeug.security import check_password_hash, generate_password_hash

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture()
def client(tmp_path, monkeypatch):
    import application
    importlib.reload(application)   # re-import so prior tests' state is dropped
    monkeypatch.setattr(application, "DATABASE", str(tmp_path / "test.db"))
    test_client = application.app.test_client()
    with test_client, application.app.app_context():
        application.get_db().executescript(
            open("schema.sql", encoding="utf-8").read())
        application.run(
            "INSERT INTO users (username, hash) VALUES (?, ?)",
            ("tester", generate_password_hash("secret99")))
        uid = application.query(
            "SELECT id FROM users WHERE username = 'tester'", one=True)["id"]
        for wk, title, lang, mins, diff, solved in [
            ("01", "Mario less", "C", 60, 3, 1),
            ("07", "Fiftyville", "SQL", 95, 5, 0),
        ]:
            application.run(
                "INSERT INTO problems (user_id, week, title, language, minutes,"
                " difficulty, notes, solved)"
                " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (uid, wk, title, lang, mins, diff, "", solved))
        yield test_client


def login(client, username="tester", password="secret99"):
    return client.post("/login", data={"username": username, "password": password},
                       follow_redirects=True)


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_landing_when_logged_out(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"Track every CS50x problem" in r.data


def test_login_wrong_password(client):
    r = client.post("/login", data={"username": "tester", "password": "nope"})
    assert r.status_code == 403
    assert b"Invalid username" in r.data


def test_login_success_and_index(client):
    r = login(client)
    assert r.status_code == 200
    assert b"tester" in r.data
    assert b"Fiftyville" in r.data


def test_index_shows_problems_grouped_by_week(client):
    login(client)
    r = client.get("/")
    assert b"Week 01" in r.data and b"Week 07" in r.data


def test_stats_requires_login(client):
    r = client.get("/stats")
    assert r.status_code == 302  # redirect to /login


def test_stats_content(client):
    login(client)
    r = client.get("/stats")
    assert r.status_code == 200
    assert b"155" in r.data          # 60+95 minutes
    assert b"SQL" in r.data


def test_log_validation_rejects_bad_week(client):
    login(client)
    r = client.post("/log", data={
        "title": "X", "week": "99", "language": "C",
        "minutes": "30", "difficulty": "3", "notes": "", "solved": "",
    }, follow_redirects=True)
    assert b"Pick a week 00-10." in r.data


def test_log_validation_rejects_bad_minutes(client):
    login(client)
    r = client.post("/log", data={
        "title": "X", "week": "01", "language": "C",
        "minutes": "-5", "difficulty": "3", "notes": "", "solved": "",
    }, follow_redirects=True)
    assert b"Minutes must be a positive number." in r.data


def test_log_success(client):
    login(client)
    r = client.post("/log", data={
        "title": "Speller", "week": "05", "language": "C",
        "minutes": "110", "difficulty": "4", "notes": "hash table",
        "solved": "on",
    }, follow_redirects=True)
    assert b"Logged Speller." in r.data


def test_passwords_are_hashed(client):
    import application
    row = application.query("SELECT hash FROM users WHERE username = 'tester'",
                             one=True)
    assert row["hash"] != "secret99"
    assert not check_password_hash(row["hash"], "wrong")
    assert check_password_hash(row["hash"], "secret99")


def test_toggle_solved(client):
    import application
    login(client)
    pid = application.query(
        "SELECT id FROM problems WHERE title = 'Fiftyville'", one=True)["id"]
    r = client.post(f"/toggle/{pid}", follow_redirects=True)
    assert b"Toggled Fiftyville." in r.data
    row = application.query("SELECT solved FROM problems WHERE id = ?", (pid,),
                            one=True)
    assert row["solved"] == 1


def test_delete_problem(client):
    import application
    login(client)
    pid = application.query(
        "SELECT id FROM problems WHERE title = 'Mario less'", one=True)["id"]
    r = client.post(f"/delete/{pid}", follow_redirects=True)
    assert b"Deleted." in r.data
    assert application.query(
        "SELECT * FROM problems WHERE id = ?", (pid,), one=True) is None


def test_problem_detail_isolation(client):
    # A problem owned by another user must not be readable through our session.
    import application
    login(client)
    application.run(
        "INSERT INTO users (username, hash) VALUES ('other', ?)",
        (generate_password_hash("x"),))
    other = application.query(
        "SELECT id FROM users WHERE username = 'other'", one=True)["id"]
    application.run(
        "INSERT INTO problems (user_id, week, title, language, minutes,"
        " difficulty, notes, solved)"
        " VALUES (?, '02', 'Secret', 'C', 10, 1, '', 0)",
        (other,))
    pid = application.query(
        "SELECT id FROM problems WHERE title = 'Secret'", one=True)["id"]
    r = client.get(f"/problem/{pid}", follow_redirects=True)
    assert b"No such problem." in r.data


def test_register_duplicate_username(client):
    r = client.post("/register", data={
        "username": "tester", "password": "secret99", "confirmation": "secret99"},
        follow_redirects=True)
    assert b"already taken" in r.data
