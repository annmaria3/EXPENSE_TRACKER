from flask import request
from flask import redirect
from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    category = request.args.get("category")

    query = """
    SELECT *
    FROM expenses
    """

    params = []

    if category:

        query += """
        WHERE category=?
        """

        params.append(category)

    query += """
    ORDER BY date DESC
    """

    cursor.execute(query, params)

    expenses = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        expenses=expenses
    )

@app.route("/add", methods=["GET","POST"])

def add():

    if request.method == "POST":

        title = request.form["title"]
        amount = request.form["amount"]
        category = request.form["category"]
        date = request.form["date"]
        note = request.form["note"]

        if not title.strip():
            return "Title cannot be empty"

        if not amount:
            return "Amount is required"

        if float(amount) <= 0:
            return "Amount must be greater than 0"

        conn = sqlite3.connect("expenses.db")

        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO expenses
        (title,amount,category,date,note)
        VALUES (?,?,?,?,?)
        """,

        (title,amount,category,date,note))

        conn.commit()

        conn.close()

        if not title:
            return "Title cannot be empty"

        if float(amount) <= 0:
            return "Amount must be greater than 0"

        return redirect("/")

    return render_template("add.html")

@app.route("/delete/<int:id>")

def delete(id):

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id=?",
        (id,)
    )

    conn.commit()

    conn.close()

    return redirect("/")

@app.route("/edit/<int:id>", methods=["GET","POST"])
def edit(id):

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    if request.method == "POST":

        title = request.form["title"]
        amount = request.form["amount"]
        category = request.form["category"]
        date = request.form["date"]
        note = request.form["note"]

        cursor.execute("""
        UPDATE expenses
        SET title=?,
            amount=?,
            category=?,
            date=?,
            note=?
        WHERE id=?
        """,

        (title, amount, category,
        date, note, id))

        conn.commit()

        conn.close()

        return redirect("/")

    cursor.execute(
        "SELECT * FROM expenses WHERE id=?",
        (id,)
    )

    expense = cursor.fetchone()

    conn.close()

    return render_template(
        "edit.html",
        expense=expense
    )

@app.route("/summary")
def summary():

    conn = sqlite3.connect("expenses.db")

    cursor = conn.cursor()

    cursor.execute("""
    SELECT SUM(amount)
    FROM expenses
    """)

    total = cursor.fetchone()[0]

    cursor.execute("""
    SELECT category,
        SUM(amount)
    FROM expenses
    GROUP BY category
    """)

    categories = cursor.fetchall()

    conn.close()

    return render_template(
        "summary.html",
        total=total,
        categories=categories
    )

if __name__ == "__main__":
    app.run(debug=True)