"""API de citas con fallas de control de acceso puestas a propósito. Datos inventados."""

from flask import Flask, abort, g, jsonify, request

app = Flask(__name__)
app.json.ensure_ascii = False
TOKENS = {"token-ana": "ana", "token-luis": "luis", "token-jefa": "jefa"}
ROLES = {"ana": "paciente", "luis": "paciente", "jefa": "admin"}
APPOINTMENTS = {
    81: {"id": 81, "paciente": "ana", "motivo": "control anual", "resultado": "c1f0e7"},
    82: {"id": 82, "paciente": "luis", "motivo": "examen reservado", "resultado": "9ab34d"},
    83: {"id": 83, "paciente": "luis", "motivo": "seguimiento", "resultado": "77e2b1"},
}
RESULTS = {"c1f0e7": "ana: normal", "9ab34d": "luis: positivo", "77e2b1": "luis: pendiente"}


@app.before_request
def authenticate() -> None:
    """Autenticación: correcta. Dice quién es, no qué puede hacer."""
    token = request.headers.get("Authorization", "").removeprefix("Bearer ")
    if token not in TOKENS:
        abort(401)
    g.user = TOKENS[token]


@app.get("/citas")
def list_appointments():
    # Paso 5: ¿qué información de otras personas sale aquí?
    return jsonify([{"id": item["id"], "resultado": item["resultado"]} for item in APPOINTMENTS.values()])


@app.get("/citas/<int:appointment_id>")
def show(appointment_id: int):
    appointment = APPOINTMENTS.get(appointment_id) or abort(404)
    return jsonify(appointment)


@app.get("/resultados/<code>")
def result(code: str):
    # "Nadie puede adivinar el código"
    return jsonify(RESULTS.get(code) or abort(404))


@app.delete("/admin/citas/<int:appointment_id>")
def delete(appointment_id: int):
    # "El botón solo le aparece a la jefa"
    APPOINTMENTS.pop(appointment_id, None) or abort(404)
    return "", 204


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
