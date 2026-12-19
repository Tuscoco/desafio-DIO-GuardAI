import sqlite3
from flask import Flask, request

app = Flask(__name__)
DB = "usuarios.db"


def init_db():
    con = sqlite3.connect(DB)
    con.execute(
        "CREATE TABLE IF NOT EXISTS usuarios ("
        "id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)"
    )
    con.execute(
        "INSERT OR IGNORE INTO usuarios (username, password) "
        "VALUES ('admin', 'senha-do-laboratorio')"
    )
    con.commit()
    con.close()


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    con = sqlite3.connect(DB)
    query = (
        "SELECT id, username FROM usuarios "
        "WHERE username = '" + username + "' AND password = '" + password + "'"
    )
    row = con.execute(query).fetchone()
    con.close()

    if row:
        return "Login OK"
    return "Credenciais inválidas", 401


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000)
