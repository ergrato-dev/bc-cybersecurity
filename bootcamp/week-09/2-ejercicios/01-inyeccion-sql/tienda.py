"""Tienda vulnerable a propósito. Úsala solo en el laboratorio."""

import hashlib
import os
from pathlib import Path

import psycopg
from flask import Flask, render_template_string, request

app = Flask(__name__)
URL = os.environ["DATABASE_URL"]
PAGE = """<!doctype html><html lang="es"><title>Tienda</title>
<form action="/buscar"><input name="q" value="{{ q }}" aria-label="Producto"><button>Buscar</button></form>
<ul>{% for name, price in rows %}<li>{{ name }}: {{ price }}</li>{% endfor %}</ul>
<form action="/entrar" method="post"><input name="usuario" aria-label="Usuario">
<input name="clave" type="password" aria-label="Clave"><button>Entrar</button></form>
<p>{{ message }}</p></html>"""


def query(sql: str, values: tuple | None = None) -> list[tuple]:
    print("SQL:", sql, "" if values is None else values, flush=True)
    with psycopg.connect(URL) as connection:
        return connection.execute(sql, values).fetchall()


@app.get("/")
@app.get("/buscar")
def search():
    text = request.args.get("q", "")
    order = request.args.get("orden", "nombre")
    # Paso 5: usa parámetros para text. Paso 6: usa una lista cerrada para order.
    rows = query(
        f"SELECT nombre, precio FROM productos WHERE publicado AND nombre ILIKE '%{text}%' ORDER BY {order}"
    )
    return render_template_string(PAGE, q=text, rows=rows)


@app.post("/entrar")
def login():
    name = request.form["usuario"]
    digest = hashlib.sha256(request.form["clave"].encode()).hexdigest()
    # Paso 5: usa parámetros.
    rows = query(f"SELECT nombre, id FROM usuarios WHERE nombre = '{name}' AND clave_sha256 = '{digest}'")
    message = f"Hola, {rows[0][0]}" if rows else "Datos incorrectos"
    return render_template_string(PAGE, q="", rows=[], message=message)


@app.errorhandler(psycopg.Error)
def database_error(error):
    # Paso 7: ¿quién debe ver este detalle?
    return f"Error de base de datos: {error}\n", 500


if __name__ == "__main__":
    with psycopg.connect(URL) as connection:
        connection.execute(Path(__file__).with_name("esquema.sql").read_text())
    app.run(host="0.0.0.0", port=5000)
