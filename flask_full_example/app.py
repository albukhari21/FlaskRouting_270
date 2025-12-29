from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Koneksi database
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Buat tabel (jalan sekali)
def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form["nm"]

        conn = get_db_connection()
        conn.execute("INSERT INTO users (name) VALUES (?)", (name,))
        conn.commit()
        conn.close()

        return render_template("success.html", name=name)

    # Untuk GET, ambil list nama
    conn = get_db_connection()
    users = conn.execute('SELECT name FROM users').fetchall()
    conn.close()

    return render_template("login.html", users=users)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
