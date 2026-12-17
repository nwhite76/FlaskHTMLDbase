# Accessing Database in HTML using Python and Flask
from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/user/<username>")
def get_user(username):

    conn = sqlite3.connect("UserAccounts.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tbl_users WHERE Username = ?",
        (username,)
    )

    user = cursor.fetchone()

    conn.close()

    if user:
        return jsonify(dict(user))

    return jsonify({"error": "User not found"})

app.run(debug=True)
