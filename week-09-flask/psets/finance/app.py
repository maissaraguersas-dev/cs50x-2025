# Problem Set 9 - C$50 Finance (CS50x 2025)
# Implementation by Messara Guersas. Distribution helpers.py/finance.db (c) CS50.

import os
import sqlite3

from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash, generate_password_hash

from helpers import apology, login_required, lookup, usd

app = Flask(__name__)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)
app.secret_key = "cs50x-2025-finance"
app.jinja_env.filters["usd"] = usd


# Minimal stand-in for cs50.SQL with the same execute() interface,
# backed by stdlib sqlite3 (keeps the app runnable without the cs50 package).
class SQL:
    def __init__(self, path):
        self.con = sqlite3.connect(path, check_same_thread=False)
        self.con.row_factory = sqlite3.Row

    def execute(self, sql, params=()):
        cur = self.con.execute(sql, params)
        self.con.commit()
        return cur.fetchall()


db = SQL("finance.db")
os.environ.setdefault("API_KEY", "pk_test_placeholder")


@app.after_request
def after_request(response):
    # Disable caching so pages always reflect fresh data.
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/")
@login_required
def index():
    # Portfolio: holdings valued at current quote prices.
    rows = db.execute(
        "SELECT symbol, SUM(shares) AS shares FROM purchases "
        "WHERE user_id = ? GROUP BY symbol",
        (session["user_id"],),
    )
    total = 0.0
    holdings = []
    for r in rows:
        if not r["shares"]:
            continue
        quote = lookup(r["symbol"]) or {"price": 0.0, "name": r["symbol"]}
        value = r["shares"] * quote["price"]
        total += value
        holdings.append({
            "symbol": r["symbol"], "name": quote["name"],
            "shares": r["shares"], "price": usd(quote["price"]),
            "total": usd(value),
        })
    cash = db.execute("SELECT cash FROM users WHERE id = ?",
                      (session["user_id"],))[0]["cash"]
    return render_template("index.html", holdings=holdings,
                           cash=usd(cash), total=usd(cash + total))


@app.route("/register", methods=["GET", "POST"])
def register():
    # Register a user with a hashed password.
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirmation = request.form.get("confirmation", "")

        if not username:
            return apology("must provide username", 400)
        if not password:
            return apology("must provide password", 400)
        if password != confirmation:
            return apology("passwords do not match", 400)
        if len(password) < 6:
            return apology("password must be at least 6 characters", 400)

        try:
            db.execute("INSERT INTO users (username, hash) VALUES (?, ?)",
                       (username, generate_password_hash(password)))
        except sqlite3.IntegrityError:
            return apology("username already taken", 400)

        rows = db.execute("SELECT id FROM users WHERE username = ?", (username,))
        session["user_id"] = rows[0]["id"]
        flash("Registered!")
        return redirect("/")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    # Log user in after verifying the password hash.
    session.clear()
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if not username:
            return apology("must provide username", 403)
        rows = db.execute("SELECT * FROM users WHERE username = ?", (username,))
        if len(rows) != 1 or not check_password_hash(rows[0]["hash"], password):
            return apology("invalid username and/or password", 403)
        session["user_id"] = rows[0]["id"]
        flash("Welcome back!")
        return redirect("/")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    # Look up a stock's current price.
    if request.method == "POST":
        symbol = request.form.get("symbol", "").strip().upper()
        if not symbol:
            return apology("missing symbol", 400)
        data = lookup(symbol)
        if not data:
            return apology("invalid symbol", 400)
        return render_template("quoted.html", quote=data)
    return render_template("quote.html")


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    # Buy shares: check affordability, then update cash and the ledger.
    if request.method == "POST":
        symbol = request.form.get("symbol", "").strip().upper()
        shares_raw = request.form.get("shares", "")
        if not symbol:
            return apology("missing symbol", 400)
        if not shares_raw.isdigit() or int(shares_raw) < 1:
            return apology("invalid number of shares", 400)
        shares = int(shares_raw)

        data = lookup(symbol)
        if not data:
            return apology("invalid symbol", 400)

        cash = db.execute("SELECT cash FROM users WHERE id = ?",
                          (session["user_id"],))[0]["cash"]
        cost = shares * data["price"]
        if cash < cost:
            return apology("can't afford it", 400)

        db.execute("UPDATE users SET cash = cash - ? WHERE id = ?",
                   (cost, session["user_id"]))
        db.execute(
            "INSERT INTO purchases (user_id, symbol, shares, price, method) "
            "VALUES (?, ?, ?, ?, 'buy')",
            (session["user_id"], symbol, shares, data["price"]),
        )
        flash("Bought " + str(shares) + " x " + symbol + "!")
        return redirect("/")

    return render_template("buy.html")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    # Sell shares: insert negative shares into the same ledger.
    rows = db.execute(
        "SELECT symbol, SUM(shares) AS shares FROM purchases "
        "WHERE user_id = ? GROUP BY symbol",
        (session["user_id"],),
    )
    owned = {r["symbol"]: r["shares"] for r in rows if r["shares"]}

    if request.method == "POST":
        symbol = request.form.get("symbol", "").strip().upper()
        shares_raw = request.form.get("shares", "")
        if not symbol:
            return apology("missing symbol", 400)
        if not shares_raw.isdigit() or int(shares_raw) < 1:
            return apology("invalid number of shares", 400)
        shares = int(shares_raw)
        if owned.get(symbol, 0) < shares:
            return apology("too many shares", 400)

        data = lookup(symbol)
        if not data:
            return apology("invalid symbol", 400)

        proceeds = shares * data["price"]
        db.execute("UPDATE users SET cash = cash + ? WHERE id = ?",
                   (proceeds, session["user_id"]))
        db.execute(
            "INSERT INTO purchases (user_id, symbol, shares, price, method) "
            "VALUES (?, ?, ?, ?, 'sell')",
            (session["user_id"], symbol, -shares, data["price"]),
        )
        flash("Sold " + str(shares) + " x " + symbol + "!")
        return redirect("/")

    return render_template("sell.html", symbols=sorted(owned.keys()))


@app.route("/history")
@login_required
def history():
    # Every transaction this user has made.
    rows = db.execute(
        "SELECT symbol, shares, price, method, timestamp FROM purchases "
        "WHERE user_id = ? ORDER BY timestamp",
        (session["user_id"],),
    )
    return render_template("history.html", rows=rows)


if __name__ == "__main__":
    app.run(debug=True)
