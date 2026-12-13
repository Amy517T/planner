
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def connect_db():
    return sqlite3.connect("tasks.db")

def init_db():
    db = connect_db()
    db.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            due_date TEXT,
            due_time TEXT,
            completed INTEGER DEFAULT 0
        )
    """)
    db.commit()
    db.close()

@app.route("/")
def home():
    db = connect_db()
    tasks = db.execute(
        "SELECT * FROM tasks ORDER BY due_date, due_time"
    ).fetchall()
    db.close()

    total = len(tasks)
    completed = sum(1 for task in tasks if task[4] == 1)

    return render_template(
        "index.html",
        tasks=tasks,
        total=total,
        completed=completed
    )

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form["title"]
    date = request.form["date"]
    time = request.form["time"]

    if title.strip():
        db = connect_db()
        db.execute(
            "INSERT INTO tasks (title, due_date, due_time) VALUES (?, ?, ?)",
            (title, date, time)
        )
        db.commit()
        db.close()

    return redirect("/")

@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    db = connect_db()
    db.execute(
        "UPDATE tasks SET completed = 1 - completed WHERE id = ?",
        (task_id,)
    )
    db.commit()
    db.close()
    return redirect("/")

@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    db = connect_db()
    db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()
    db.close()
    return redirect("/")

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
