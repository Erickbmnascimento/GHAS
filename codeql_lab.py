import sqlite3
from flask import Flask, request, escape

app = Flask(__name__)


@app.route("/user")
def get_user():
    user_id = request.args.get("id")

    conn = sqlite3.connect("lab.db")

    result = conn.execute(
        "SELECT * FROM users WHERE id = ?",
        (user_id,)
    ).fetchall()

    conn.close()

    return str(result)


@app.route("/welcome")
def welcome():
    name = request.args.get("name", "")

    return "<h1>Welcome " + escape(name) + "</h1>"