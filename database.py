# create_table, add, get,  update, delete

import sqlite3

DB_NAME = "expenses.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()
    # Expenses Class Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,	
            category TEXT,
            amount REAL,
            date TEXT,
            note TEXT
        )
    """)
    # Budget Class Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS budgets (
            month TEXT PRIMARY KEY,
            budget_limit REAL
        )
    """)
    # Debt class Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS debts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            person TEXT,
            amount REAL,
            type TEXT,
            date TEXT,
            is_paid INTEGER DEFAULT 0,
            note TEXT
        )
    """)
    conn.commit()
    conn.close()

def add_expense(expense):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO expenses (title, category, amount, date, note) VALUES (?, ?, ?, ?, ?)",
        (expense.title, expense.category, expense.amount, expense.date, expense.note)
    )
    conn.commit()
    conn.close()

def get_expenses():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, category, amount, date, note FROM expenses ORDER BY date DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def update_expense(expense):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE expenses SET title=?, category=?, amount=?, date=?, note=? WHERE id=?",
        (expense.title, expense.category, expense.amount, expense.date, expense.note, expense.id)
    )
    conn.commit()
    conn.close()

def delete_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id=?", (expense_id,))
    conn.commit()
    conn.close()
    
def get_total_by_month(month):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COALESCE(SUM(amount), 0) FROM expenses WHERE date LIKE ?", (month + '%',))
    total = cursor.fetchone()[0]
    conn.close()
    return total

def add_budget(budget):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT OR REPLACE INTO budgets (month, budget_limit) VALUES (?, ?)",
        (budget.month, budget.budget_limit)
    )
    conn.commit()
    conn.close()

def get_budget(month):
    from budget import Budget
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT month, budget_limit FROM budgets WHERE month = ?", (month,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return Budget(month=row[0], budget_limit=row[1])
    else:
        return Budget(month=month, budget_limit=0)

def get_monthly_summary():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT SUBSTR(date, 1, 7) AS month,
               COALESCE(SUM(amount), 0) AS total,
               COUNT(*) AS count
        FROM expenses
        GROUP BY SUBSTR(date, 1, 7)
        ORDER BY month
    """)
    rows = cursor.fetchall()
    conn.close()
    return rows

def add_debt(debt):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO debts (person, amount, type, date, is_paid, note) VALUES (?, ?, ?, ?, ?, ?)",
        (debt.person, debt.amount, debt.type, debt.date, debt.is_paid, debt.note)
    )
    conn.commit()
    conn.close()

def get_debts():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, person, amount, type, date, is_paid, note FROM debts ORDER BY date DESC")
    rows = cursor.fetchall()
    conn.close()
    return rows

def mark_debt_paid(debt_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE debts SET is_paid=1 WHERE id=?", (debt_id,))
    conn.commit()
    conn.close()

def get_debt_summary():
    # Returns: (total_i_owe_unpaid, total_they_owe_unpaid)
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COALESCE(SUM(amount), 0) FROM debts WHERE type='I OWE' AND is_paid=0")
    i_owe = cursor.fetchone()[0]
    cursor.execute("SELECT COALESCE(SUM(amount), 0) FROM debts WHERE type='THEY OWE' AND is_paid=0")
    they_owe = cursor.fetchone()[0]
    conn.close()
    return i_owe, they_owe
