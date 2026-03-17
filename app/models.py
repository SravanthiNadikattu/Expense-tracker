import sqlite3
from pathlib import Path
from collections import defaultdict
from datetime import datetime, timedelta

DB_PATH = Path("database/expenses.db")

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS income (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            date TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            amount REAL,
            category TEXT,
            note TEXT
        )
    """)

    conn.commit()
    conn.close()

# ---------------- DATE UTILS ----------------
def last_month_range():
    today = datetime.today()
    last_day_prev_month = today.replace(day=1) - timedelta(days=1)
    first_day_prev_month = last_day_prev_month.replace(day=1)
    return (
        first_day_prev_month.strftime("%Y-%m-%d"),
        last_day_prev_month.strftime("%Y-%m-%d")
    )

# ---------------- ADD DATA ----------------
def add_income(amount, date):
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO income (amount, date) VALUES (?, ?)",
        (amount, date)
    )
    conn.commit()
    conn.close()

def add_expense(date, amount, category, note):
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO expenses (date, amount, category, note) VALUES (?, ?, ?, ?)",
        (date, amount, category, note)
    )
    conn.commit()
    conn.close()

# ---------------- READ DATA ----------------
def get_total_income_last_month():
    start, end = last_month_range()
    conn = get_db_connection()
    result = conn.execute(
        "SELECT SUM(amount) as total FROM income WHERE date BETWEEN ? AND ?",
        (start, end)
    ).fetchone()
    conn.close()
    return result["total"] or 0

def fetch_last_month_expenses():
    start, end = last_month_range()
    conn = get_db_connection()
    rows = conn.execute(
        "SELECT * FROM expenses WHERE date BETWEEN ? AND ?",
        (start, end)
    ).fetchall()
    conn.close()
    return rows

# ---------------- ANALYSIS ----------------
def analyze_last_month_expenses():
    expenses = fetch_last_month_expenses()

    variable_totals = defaultdict(float)
    rent_total = 0
    total_expense = 0

    for e in expenses:
        total_expense += e["amount"]
        if e["category"] == "Rent":
            rent_total += e["amount"]
        else:
            variable_totals[e["category"]] += e["amount"]

    highest = lowest = None
    if variable_totals:
        highest = max(variable_totals, key=variable_totals.get)
        lowest = min(variable_totals, key=variable_totals.get)

    return {
        "variable_totals": dict(variable_totals),
        "rent": rent_total,
        "highest": highest,
        "lowest": lowest,
        "total_expense": total_expense
    }