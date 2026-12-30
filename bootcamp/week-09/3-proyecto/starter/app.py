"""Aplicación de registros. Tiene fallas de seguridad: encuéntralas y corrígelas."""

import os
import secrets
from pathlib import Path

import psycopg
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from flask import Flask, abort, redirect, render_template, request, session

URL = os.environ["DATABASE_URL"]
FOLDER = Path(__file__).parent
hasher = PasswordHasher()

app = Flask(__name__)
app.secret_key = secrets.token_bytes(32)
app.config.update(SESSION_COOKIE_HTTPONLY=False, SESSION_COOKIE_SAMESITE=None)


def query(sql: str, values: tuple | None = None) -> list[tuple]:
    with psycopg.connect(URL) as connection:
        cursor = connection.execute(sql, values)
        return cursor.fetchall() if cursor.description else []


def reset_db() -> None:
    """Recrea las tablas y los datos de práctica."""
    query((FOLDER / "esquema.sql").read_text())
    query((FOLDER / "datos.sql").read_text())
    query("UPDATE usuarios SET clave_hash = %s", (hasher.hash("canta lento perro azul"),))


def require_user() -> str:
    if "user" not in session:
        abort(401)
    return session["user"]


@app.get("/")
def home():
    text = request.args.get("q", "")
    order = request.args.get("orden", "titulo")
    rows = query(
        f"SELECT id, titulo, autor FROM registros WHERE publico AND titulo ILIKE '%{text}%' ORDER BY {order}"
    )
    return render_template("lista.html", rows=rows, q=text, heading="Registros públicos")


@app.post("/entrar")
def login():
    name = request.form.get("usuario", "")
    rows = query("SELECT clave_hash FROM usuarios WHERE nombre = %s", (name,))
    try:
        hasher.verify(rows[0][0] if rows else hasher.hash("nadie"), request.form.get("clave", ""))
    except VerifyMismatchError:
        abort(401)
    session["user"] = name
    return redirect("/")


@app.get("/mis-registros")
def mine():
    user = require_user()
    rows = query(f"SELECT id, titulo, autor FROM registros WHERE autor = '{user}' ORDER BY id")
    return render_template("lista.html", rows=rows, q="", heading="Mis registros")


@app.get("/registros/<int:record_id>")
def detail(record_id: int):
    rows = query("SELECT id, titulo, detalle, autor, publico FROM registros WHERE id = %s", (record_id,))
    if not rows or not (rows[0][4] or rows[0][3] == session.get("user")):
        abort(404)
    return render_template("detalle.html", record=rows[0])


@app.post("/registros")
def create():
    user = require_user()
    query(
        "INSERT INTO registros (titulo, detalle, autor, publico) VALUES (%s, %s, %s, true)",
        (request.form["titulo"], request.form["detalle"], user),
    )
    return redirect("/mis-registros")


@app.route("/registros/<int:record_id>/eliminar", methods=["GET", "POST"])
def delete(record_id: int):
    user = require_user()
    query("DELETE FROM registros WHERE id = %s AND autor = %s", (record_id, user))
    return redirect("/mis-registros")


@app.errorhandler(psycopg.Error)
def database_error(error):
    return f"<pre>{error}</pre>", 500


if __name__ == "__main__":
    reset_db()
    app.run(host="0.0.0.0", port=5000)
