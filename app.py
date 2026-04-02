from flask import Flask, render_template, request, jsonify
import sqlite3, os
from datetime import datetime

app = Flask(__name__)
DB_PATH = "expenses.db"

# ── Database setup ──────────────────────────────────────────────────────────

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id       INTEGER PRIMARY KEY AUTOINCREMENT,
                title    TEXT    NOT NULL,
                amount   REAL    NOT NULL,
                category TEXT    NOT NULL,
                date     TEXT    NOT NULL
            )
        """)
        conn.commit()

# ── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/expenses", methods=["GET"])
def get_expenses():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM expenses ORDER BY date DESC"
        ).fetchall()
    return jsonify([dict(r) for r in rows])

@app.route("/expenses", methods=["POST"])
def add_expense():
    data = request.get_json()
    title    = data.get("title", "").strip()
    amount   = data.get("amount")
    category = data.get("category", "Other").strip()
    date     = data.get("date") or datetime.today().strftime("%Y-%m-%d")

    if not title or amount is None:
        return jsonify({"error": "Title and amount are required."}), 400
    try:
        amount = float(amount)
        if amount <= 0:
            raise ValueError
    except ValueError:
        return jsonify({"error": "Amount must be a positive number."}), 400

    with get_db() as conn:
        cur = conn.execute(
            "INSERT INTO expenses (title, amount, category, date) VALUES (?,?,?,?)",
            (title, amount, category, date)
        )
        conn.commit()
        new_id = cur.lastrowid

    return jsonify({"id": new_id, "title": title, "amount": amount,
                    "category": category, "date": date}), 201

@app.route("/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    with get_db() as conn:
        conn.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
        conn.commit()
    return jsonify({"message": "Deleted."}), 200

@app.route("/summary", methods=["GET"])
def summary():
    with get_db() as conn:
        rows = conn.execute(
            "SELECT category, SUM(amount) as total FROM expenses GROUP BY category"
        ).fetchall()
        total = conn.execute("SELECT SUM(amount) as t FROM expenses").fetchone()["t"] or 0
    return jsonify({"by_category": [dict(r) for r in rows], "total": total})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
