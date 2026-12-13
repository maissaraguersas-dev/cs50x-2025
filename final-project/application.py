# CS50x 2025 Final Project - Companion
# A practice-problem tracker for CS50x students, by Messara Guersas.
# Stack: Flask + SQLite (parameterized SQL throughout), Jinja templates,
# server-rendered pages with a small amount of progressive-enhancement JS.

import sqlite3

from flask import (
    Flask, flash, g, redirect, render_template, request, session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

DATABASE = "companion.db"
SELECTED_WEEKS = [f"{i:02d}" for i in range(11)]

app = Flask(__name__)
app.secret_key = "companion-dev-key-change-in-production"


# ---------- database plumbing ----------
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE, check_same_thread=False)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def query(sql, params=(), one=False):
    cur = get_db().execute(sql, params)
    rows = cur.fetchall()
    return (rows[0] if rows else None) if one else rows


def run(sql, params=()):
    con = get_db()
    cur = con.execute(sql, params)
    con.commit()
    return cur


# ---------- helpers ----------
def current_user():
    uid = session.get("user_id")
    if uid is None:
        return None
    return query("SELECT * FROM users WHERE id = ?", (uid,), one=True)


@app.context_processor
def inject_user():
    return {"user": current_user(), "weeks": SELECTED_WEEKS}


# ---------- auth ----------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirmation = request.form.get("confirmation", "")
        if not username or not password:
            flash("Username and password are required.")
        elif password != confirmation:
            flash("Passwords do not match.")
        elif len(password) < 6:
            flash("Password must be at least 6 characters.")
        else:
            try:
                run("INSERT INTO users (username, hash) VALUES (?, ?)",
                    (username, generate_password_hash(password)))
                flash("Account created - please log in.")
                return redirect(url_for("login"))
            except sqlite3.IntegrityError:
                flash("That username is already taken.")
        return render_template("register.html"), 400
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        row = query("SELECT * FROM users WHERE username = ?", (username,), one=True)
        if row is None or not check_password_hash(row["hash"], password):
            flash("Invalid username and/or password.")
            return render_template("login.html"), 403
        session["user_id"] = row["id"]
        flash("Welcome back!")
        return redirect(url_for("index"))
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out.")
    return redirect(url_for("index"))


# ---------- pages ----------
@app.route("/")
def index():
    if session.get("user_id") is None:
        return render_template("landing.html")
    problems = query(
        "SELECT * FROM problems WHERE user_id = ? ORDER BY solved DESC, week, title",
        (session["user_id"],))
    by_week = {}
    for p in problems:
        by_week.setdefault(p["week"], []).append(p)
    stats = {
        "total": len(problems),
        "solved": sum(1 for p in problems if p["solved"]),
        "hours": round(sum(p["minutes"] for p in problems) / 60.0, 1),
    }
    return render_template("index.html", by_week=by_week, stats=stats)


@app.route("/log", methods=["GET", "POST"])
def log_problem():
    if session.get("user_id") is None:
        return redirect(url_for("login"))
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        week = request.form.get("week", "")
        language = request.form.get("language", "").strip()
        minutes = request.form.get("minutes", "")
        difficulty = request.form.get("difficulty", "3")
        notes = request.form.get("notes", "").strip()
        solved = 1 if request.form.get("solved") else 0

        errors = []
        if not title:
            errors.append("Title is required.")
        if week not in SELECTED_WEEKS:
            errors.append("Pick a week 00-10.")
        if not language:
            errors.append("Language is required.")
        if not (minutes.isdigit() and int(minutes) > 0):
            errors.append("Minutes must be a positive number.")
        elif int(minutes) > 24 * 60:
            errors.append("Minutes must be under 24 hours.")
        if not (difficulty.isdigit() and 1 <= int(difficulty) <= 5):
            errors.append("Difficulty must be 1-5.")

        if errors:
            for e in errors:
                flash(e)
            return render_template("log.html", form=request.form), 400

        run(
            "INSERT INTO problems (user_id, week, title, language, minutes,"
            " difficulty, notes, solved) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (session["user_id"], week, title, language, int(minutes),
             int(difficulty), notes, solved))
        flash("Logged " + title + ".")
        return redirect(url_for("index"))

    return render_template("log.html", form={})


@app.route("/problem/<int:pid>")
def problem_detail(pid):
    if session.get("user_id") is None:
        return redirect(url_for("login"))
    p = query("SELECT * FROM problems WHERE id = ? AND user_id = ?",
              (pid, session["user_id"]), one=True)
    if p is None:
        flash("No such problem.")
        return redirect(url_for("index"))
    return render_template("problem.html", p=p)


@app.route("/toggle/<int:pid>", methods=["POST"])
def toggle_solved(pid):
    if session.get("user_id") is None:
        return redirect(url_for("login"))
    p = query("SELECT * FROM problems WHERE id = ? AND user_id = ?",
              (pid, session["user_id"]), one=True)
    if p is None:
        flash("No such problem.")
        return redirect(url_for("index"))
    run("UPDATE problems SET solved = 1 - solved WHERE id = ?", (pid,))
    flash("Toggled " + p["title"] + ".")
    return redirect(url_for("index"))


@app.route("/delete/<int:pid>", methods=["POST"])
def delete_problem(pid):
    if session.get("user_id") is None:
        return redirect(url_for("login"))
    run("DELETE FROM problems WHERE id = ? AND user_id = ?",
        (pid, session["user_id"]))
    flash("Deleted.")
    return redirect(url_for("index"))


@app.route("/stats")
def stats():
    if session.get("user_id") is None:
        return redirect(url_for("login"))
    rows = query("SELECT * FROM problems WHERE user_id = ?",
                 (session["user_id"],))
    per_week = []
    for wk in SELECTED_WEEKS:
        items = [r for r in rows if r["week"] == wk]
        if items:
            per_week.append({
                "week": wk,
                "count": len(items),
                "solved": sum(1 for r in items if r["solved"]),
                "minutes": sum(r["minutes"] for r in items),
                "avg_difficulty": round(
                    sum(r["difficulty"] for r in items) / len(items), 1),
            })
    by_language = {}
    for r in rows:
        by_language[r["language"]] = by_language.get(r["language"], 0) + r["minutes"]
    top_language = max(by_language, key=by_language.get) if by_language else None
    return render_template("stats.html", per_week=per_week, by_language=by_language,
                           top_language=top_language,
                           total_minutes=sum(r["minutes"] for r in rows))


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/health")
def health():
    get_db().execute("SELECT 1")
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True)
