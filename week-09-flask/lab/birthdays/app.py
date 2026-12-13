#!/usr/bin/env python3
# Week 9 Lab - Birthdays (CS50x 2025)
# A small Flask app: list birthdays, add a birthday via a POST form.

import sqlite3

from flask import Flask, flash, redirect, render_template, request

app = Flask(__name__)
app.secret_key = "cs50x-2025-birthdays"

# One connection; row_factory gives dict-like rows for templates.
con = sqlite3.connect("birthdays.db", check_same_thread=False)
con.row_factory = sqlite3.Row


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        month = request.form.get("month", "").strip()
        day = request.form.get("day", "").strip()

        # Validate: non-empty name, month 1-12, day 1-31 (all integers).
        error = None
        if not name:
            error = "Missing name"
        elif not (month.isdigit() and 1 <= int(month) <= 12):
            error = "Invalid month (1-12)"
        elif not (day.isdigit() and 1 <= int(day) <= 31):
            error = "Invalid day (1-31)"

        if error:
            flash(error)
        else:
            with con:
                con.execute(
                    "INSERT INTO birthdays (name, month, day) VALUES (?, ?, ?)",
                    (name, int(month), int(day)),
                )
            flash("Added " + name + "!")
        return redirect("/")

    rows = con.execute("SELECT * FROM birthdays ORDER BY month, day").fetchall()
    return render_template("index.html", birthdays=rows)


if __name__ == "__main__":
    app.run(debug=True)
