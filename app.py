import sqlite3
from flask import Flask,request,render_template,redirect,url_for

app=Flask(__name__)
def create_database():
    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS expenses(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        expense_name TEXT,
        amount REAL,
        category TEXT,
        date TEXT
    )
    """)

    conn.commit()
    conn.close()
@app.route("/")
def home():
    return render_template ("index.html")

@app.route("/add")
def add():
    return render_template("add.html")

@app.route("/expenses")
def expenses():
    search = request.args.get("search")
    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")

    all_expenses = cursor.fetchall()

    conn.close()

    print(all_expenses)

    return render_template(
    "expenses.html",
    expenses=all_expenses) 

@app.route("/submit", methods=["POST"])
def submit_expense():

    name = request.form.get("expense_name")
    amount = request.form.get("amount")
    category = request.form.get("category")
    date = request.form.get("date")

    print(request.form)

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses (expense_name, amount, category, date)
        VALUES (?, ?, ?, ?)
    """, (name, amount, category, date))

    conn.commit()
    conn.close()

    return redirect(url_for("expenses"))

@app.route("/delete/<int:id>")
def delete(id):

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("expenses"))

@app.route("/edit/<int:id>")
def edit(id):

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (id,)
    )

    expense = cursor.fetchone()

    conn.close()

    return render_template(
        "edit.html",
        expense=expense
    )
@app.route("/update/<int:id>", methods=["POST"])
def update(id):

    name = request.form.get("expense_name")
    amount = request.form.get("amount")
    category = request.form.get("category")
    date = request.form.get("date")

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE expenses
        SET expense_name = ?,
            amount = ?,
            category = ?,
            date = ?
        WHERE id = ?
        """,
        (name, amount, category, date, id)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("expenses"))


if __name__ == "__main__":
    create_database()      # <-- This creates the table
    app.run(debug=True)