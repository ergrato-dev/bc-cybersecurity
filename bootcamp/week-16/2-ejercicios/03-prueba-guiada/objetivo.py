"""Aplicación de práctica con fallas puestas a propósito. Solo para el laboratorio."""

from flask import Flask, abort, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False
LOANS = {
    41: {"socio": "ana", "libro": "Cien años de soledad", "telefono": "300 000 0001"},
    42: {"socio": "luis", "libro": "La vorágine", "telefono": "300 000 0002"},
}


@app.get("/")
def home():
    return "Biblioteca Ejemplo. Prueba /prestamos/41 o /buscar?q=voragine\n"


@app.get("/robots.txt")
def robots():
    return "User-agent: *\nDisallow: /respaldo/\n", {"Content-Type": "text/plain"}


@app.get("/respaldo/")
def backup():
    return "copia-socios-2026.csv\ncopia-socios-2025.csv\n", {"Content-Type": "text/plain"}


@app.get("/prestamos/<int:loan_id>")
def loan(loan_id: int):
    user = request.headers.get("X-Usuario") or abort(401)  # Sesión simplificada.
    record = LOANS.get(loan_id) or abort(404)
    return jsonify({**record, "consultado_por": user})


@app.get("/buscar")
def search():
    text = request.args.get("q", "")
    return f"<h1>Resultados de {text}</h1>"


@app.errorhandler(404)
def missing(error):
    return "No encontrado\n", 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
