"""API de registros. Autentica bien y no autoriza. Completa los TODO."""

import hashlib
import os
import time
from pathlib import Path

import psycopg
from flask import Flask, abort, g, jsonify, request
from psycopg import sql
from psycopg.rows import dict_row

from policy import can, editable_fields, visible_fields

URL = os.environ["DATABASE_URL"]
FOLDER = Path(__file__).parent
LIMIT, WINDOW = 30, 60  # Peticiones por usuario y segundos.

app = Flask(__name__)
app.json.ensure_ascii = False
recent: dict[str, list[float]] = {}


def query(statement, values: tuple | None = None) -> list[dict]:
    with psycopg.connect(URL, row_factory=dict_row) as connection:
        cursor = connection.execute(statement, values)
        return cursor.fetchall() if cursor.description else []


def reset_db() -> None:
    """Recrea las tablas y los datos de práctica."""
    query((FOLDER / "esquema.sql").read_text())
    query((FOLDER / "datos.sql").read_text())
    recent.clear()


@app.before_request
def authenticate() -> None:
    """Listo: token opaco. En la base solo está su hash."""
    token = request.headers.get("Authorization", "").removeprefix("Bearer ")
    rows = query(
        """SELECT u.nombre, u.rol FROM sesiones s JOIN usuarios u ON u.nombre = s.usuario
           WHERE s.token_sha256 = %s AND s.vence > now()""",
        (hashlib.sha256(token.encode()).hexdigest(),),
    )
    if not rows:
        abort(401)
    g.user = rows[0]
    # TODO 7: límite por usuario. Conserva en recent[nombre] solo los momentos
    # (time.monotonic) de los últimos WINDOW segundos. Si ya hay LIMIT, abort(429).


def audit(action: str, record_id: int, allowed: bool) -> None:
    """Listo: guarda la decisión."""
    query(
        "INSERT INTO auditoria (usuario, accion, registro_id, permitido) VALUES (%s, %s, %s, %s)",
        (g.user["nombre"], action, record_id, allowed),
    )


def get_allowed(record_id: int, action: str) -> dict:
    """Devuelve el registro si la persona puede hacer action; si no, corta la petición."""
    rows = query("SELECT * FROM registros WHERE id = %s", (record_id,))
    if not rows:
        abort(404)
    # TODO 4: decide con can. Si no puede "ver", abort(404). Si puede ver y no hacer
    # action, abort(403).
    # TODO 8: llama a audit con la decisión, antes de cortar.
    return rows[0]


def present(record: dict) -> dict:
    # TODO 6: devuelve solo los campos de visible_fields(g.user).
    return record


@app.get("/registros")
def list_records():
    rows = query("SELECT * FROM registros ORDER BY id")
    # TODO 5: incluye solo los que can permite "ver".
    return jsonify([present(row) for row in rows])


@app.get("/registros/<int:record_id>")
def show(record_id: int):
    return jsonify(present(get_allowed(record_id, "ver")))


@app.patch("/registros/<int:record_id>")
def update(record_id: int):
    get_allowed(record_id, "editar")
    changes = request.get_json()
    if not isinstance(changes, dict) or not changes:
        abort(400)
    # TODO 9: abort(400) si changes trae algún campo fuera de editable_fields(g.user).
    # sql.Identifier escribe nombres de columna de forma segura.
    columns = sql.SQL(", ").join(sql.SQL("{} = %s").format(sql.Identifier(name)) for name in changes)
    statement = sql.SQL("UPDATE registros SET {} WHERE id = %s RETURNING *").format(columns)
    return jsonify(present(query(statement, (*changes.values(), record_id))[0]))


@app.delete("/registros/<int:record_id>")
def delete(record_id: int):
    get_allowed(record_id, "eliminar")
    query("DELETE FROM registros WHERE id = %s", (record_id,))
    return "", 204


# TODO 10: un manejador para Exception que responda 500 con un mensaje general y
# registre el detalle con app.logger.exception. Los errores HTTP (abort) se devuelven
# igual: revisa isinstance(error, HTTPException), de werkzeug.exceptions.

if __name__ == "__main__":
    reset_db()
    app.run(host="0.0.0.0", port=5000)
