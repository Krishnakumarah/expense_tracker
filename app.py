import sqlite3
from flask import Flask,request,render_template,redirect,url_for

app=Flask(__name__)

@app.route("/")
def home():
    return render_template ("index.html")

@app.route("/add")
def add():
    return render_template("add.html")


@app.route("/submit", methods=["POST"])
def submit_expense():

    name = request.form.get("expense_name")
    amount = request.form.get("amount")
    category = request.form.get("category")
    date = request.form.get("date")

    conn = sqlite3.connect("expense.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO expenses(expense_name, amount, category, date)
        VALUES (?, ?, ?, ?)
    """, (name, amount, category, date))

    conn.commit()
    conn.close()

    return """<!DOCTYPE html>
<html>
<body>

    <h1>expense added successfully</h1>
    <button type="button" ><a href="/">add expense</a></button>
    </form>

</body>
</html>"""

if __name__=="__main__":
    app.run(debug=True)
