"""Sistema de solicitudes. Funciona. ¿Lo publicarías?

INSEGURO A PROPÓSITO: úsalo solo en el laboratorio.
"""

import hashlib
import os
import time
from pathlib import Path

import psycopg
from flask import Flask, abort, g, jsonify, request
from psycopg.rows import dict_row

URL = os.environ["DATABASE_URL"]
app = Flask(__name__)
app.json.ensure_ascii = False


def query(statement: str, values: tuple | None = None) -> list[dict]:
    with psycopg.connect(URL, row_factory=dict_row) as connection:
        cursor = connection.execute(statement, values)
        return cursor.fetchall() if cursor.description else []


def reset_db() -> None:
    query((Path(__file__).parent / "esquema.sql").read_text())


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def audit(action: str, user: str, allowed: bool, record_id: int | None = None) -> None:
    query(
        "INSERT INTO auditoria (accion, usuario, permitido, solicitud_id) VALUES (%s, %s, %s, %s)",
        (action, user, allowed, record_id),
    )


@app.before_request
def authenticate() -> None:
    if request.endpoint in ("register", "login", "static", None):
        return
    token = request.headers.get("Authorization", "").removeprefix("Bearer ")
    rows = query(
        "SELECT u.* FROM sesiones s JOIN usuarios u ON u.nombre = s.usuario WHERE s.token = %s",
        (token,),
    )
    if not rows:
        abort(401)
    g.user = rows[0]


@app.post("/registro")
def register():
    data = request.get_json()
    query(
        "INSERT INTO usuarios (nombre, correo, clave_hash, rol) VALUES (%s, %s, %s, %s)",
        (data["nombre"], data["correo"], hash_password(data["clave"]), data.get("rol", "cliente")),
    )
    return jsonify({"nombre": data["nombre"]}), 201


@app.post("/sesion")
def login():
    data = request.get_json()
    rows = query("SELECT * FROM usuarios WHERE nombre = %s", (data["nombre"],))
    if not rows:
        return jsonify({"error": "Ese usuario no existe"}), 401
    if rows[0]["clave_hash"] != hash_password(data["clave"]):
        return jsonify({"error": "Clave incorrecta"}), 401
    token = f"{data['nombre']}-{int(time.time() * 1000)}"
    query(
        "INSERT INTO sesiones (token, usuario, vence) VALUES (%s, %s, now() + interval '30 minutes')",
        (token, data["nombre"]),
    )
    return jsonify({"token": token}), 201


@app.get("/mis-datos")
def my_data():
    return jsonify(g.user)


@app.post("/solicitudes")
def create():
    data = request.get_json()
    rows = query(
        "INSERT INTO solicitudes (dueno, titulo) VALUES (%s, %s) RETURNING id",
        (g.user["nombre"], data["titulo"]),
    )
    return jsonify(rows[0]), 201


def find(record_id: int) -> dict:
    rows = query("SELECT * FROM solicitudes WHERE id = %s", (record_id,))
    return rows[0] if rows else abort(404)


@app.get("/solicitudes/<int:record_id>")
def show(record_id: int):
    return jsonify(find(record_id))


@app.get("/solicitudes/<int:record_id>/pagina")
def page(record_id: int):
    record = find(record_id)
    return f"<h1>{record['titulo']}</h1><p>Estado: {record['estado']}</p>"


@app.post("/solicitudes/<int:record_id>/cerrar")
def close(record_id: int):
    rows = query("UPDATE solicitudes SET estado = 'cerrada' WHERE id = %s RETURNING *", (record_id,))
    return jsonify(rows[0]) if rows else abort(404)


@app.get("/buscar")
def search():
    text = request.args.get("q", "")
    return jsonify(
        query(
            f"SELECT * FROM solicitudes WHERE dueno = '{g.user['nombre']}' AND titulo ILIKE '%{text}%' ORDER BY id"
        )
    )


@app.errorhandler(psycopg.Error)
def failure(error):
    return jsonify({"error": str(error)}), 500


if __name__ == "__main__":
    reset_db()
    app.run(host="0.0.0.0", port=5000)
