from flask import Flask, render_template, jsonify, request
import sqlite3

app = Flask(__name__)

DB = "team.db"


def init_db():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            available INTEGER DEFAULT 0
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]

    if count == 0:
        users = [
            ("Rishitha", 1),
            ("Rahul", 0),
            ("Priya", 1),
            ("Kiran", 0),
            ("Sneha", 1)
        ]

        cursor.executemany(
            "INSERT INTO users(name, available) VALUES (?, ?)",
            users
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/users")
def get_users():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = [dict(row) for row in cursor.fetchall()]

    conn.close()

    return jsonify(users)


@app.route("/toggle/<int:user_id>", methods=["POST"])
def toggle_user(user_id):

    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT available FROM users WHERE id=?",
        (user_id,)
    )

    current = cursor.fetchone()[0]
    new_status = 0 if current else 1

    cursor.execute(
        "UPDATE users SET available=? WHERE id=?",
        (new_status, user_id)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "available": new_status
    })


if __name__ == "__main__":
    init_db()
    app.run(debug=True)