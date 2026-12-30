"""API de cuentas con campos de más y sin límites, a propósito. Datos inventados."""

import secrets
import time

from flask import Flask, abort, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False
USERS = {
    "ana": {"nombre": "ana", "ciudad": "Tunja", "correo": "ana@example.com", "rol": "cliente", "clave_hash": "$argon2id$…"},
    "luis": {"nombre": "luis", "ciudad": "Pasto", "correo": "luis@example.com", "rol": "cliente", "clave_hash": "$argon2id$…"},
}
CODE = f"{secrets.randbelow(10_000):04}"
attempts: list[float] = []


@app.get("/usuarios/<name>")
def profile(name: str):
    """Perfil público. La aplicación solo muestra nombre y ciudad."""
    return jsonify(USERS.get(name) or abort(404))


@app.patch("/usuarios/ana")
def update():
    """Ana edita su perfil. Para simplificar, se supone que ya se autenticó."""
    changes = request.get_json()
    USERS["ana"].update(changes)
    return jsonify(USERS["ana"])


@app.post("/recuperar")
def recover():
    """Comprueba el código de 4 dígitos enviado por correo."""
    now = time.monotonic()
    # Paso 5: conserva en attempts solo los intentos de los últimos 60 segundos.
    # Si ya hay 5, responde 429. Si no, agrega now.
    if secrets.compare_digest(str(request.get_json().get("codigo", "")), CODE):
        return jsonify({"resultado": "cuenta recuperada"})
    abort(400)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
