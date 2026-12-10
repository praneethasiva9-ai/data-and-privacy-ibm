from flask import Flask, render_template, request
import sqlite3
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
DB = Path(__file__).with_name("privacy_checker.db")

RULES = {
    "Full name": ("Medium", "Share only when needed. Avoid posting it with other identifying details."),
    "Email address": ("Medium", "Avoid publishing your email on public websites."),
    "Phone number": ("High", "Do not share publicly. Watch out for scam calls and messages."),
    "Home address": ("High", "Keep it private and share only with trusted services."),
    "Password": ("Very High", "Never share passwords. Use a unique, strong password for every account."),
    "Bank account details": ("Very High", "Never send these details through untrusted channels."),
    "Date of birth": ("High", "Avoid sharing your full date of birth publicly."),
    "Favourite colour": ("Low", "Usually low risk by itself, but avoid combining many personal details.")
}

def db():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def setup():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS checks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data_type TEXT, risk TEXT, advice TEXT, checked_at TEXT)""")

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        kind = request.form.get("data_type", "")
        if kind in RULES:
            risk, advice = RULES[kind]
            with db() as con:
                con.execute("INSERT INTO checks (data_type,risk,advice,checked_at) VALUES (?,?,?,?)",
                            (kind, risk, advice, datetime.now().strftime("%Y-%m-%d %H:%M")))
            result = {"kind": kind, "risk": risk, "advice": advice}
    with db() as con:
        history = con.execute("SELECT * FROM checks ORDER BY id DESC LIMIT 10").fetchall()
    return render_template("index.html", result=result, history=history, data_types=list(RULES))

@app.route("/clear", methods=["POST"])
def clear():
    with db() as con:
        con.execute("DELETE FROM checks")
    return home()

if __name__ == "__main__":
    setup()
    app.run(debug=True)
