"""Vista previa de enlaces, vulnerable a SSRF, y un permiso que falla abierto."""

import threading
import urllib.request

from flask import Flask, abort, redirect, request

public = Flask("publica")  # Puerto 5000: la única que ve el visitante.
internal = Flask("interna")  # Puerto 5002: solo dentro del servidor.
catalog = Flask("catalogo")  # Puerto 5003: un sitio externo legítimo.
ROLES = {"ana": "cliente", "jefa": "admin"}
ALLOWED = "http://127.0.0.1:5003/"


@public.get("/vista")
def preview():
    url = request.args["url"]
    # Paso 2: lista de prohibidos. Paso 3: lista cerrada. Paso 4: redirecciones.
    with urllib.request.urlopen(url, timeout=3) as response:
        return response.read(2000), 200, {"Content-Type": "text/plain; charset=utf-8"}


def is_admin(name: str) -> bool:
    try:
        return ROLES[name] == "admin"
    except Exception:
        return True  # "Si algo falla, no bloqueemos a nadie"


@public.get("/panel")
def panel():
    if not is_admin(request.args.get("usuario", "")):
        abort(403)
    return "Panel de administración\n"


@public.errorhandler(Exception)
def failure(error):
    return f"No se pudo: {type(error).__name__}\n", getattr(error, "code", None) or 502


@internal.get("/")
def secrets_page():
    return "INTERNO: clave de la base = no-deberias-ver-esto\n"


@catalog.get("/producto")
def product():
    return "Café de origen, 32000\n"


@catalog.get("/ir")
def go():
    """Redirección abierta: envía a donde diga el parámetro."""
    return redirect(request.args["a"])


if __name__ == "__main__":
    for service, port in ((internal, 5002), (catalog, 5003)):
        threading.Thread(target=service.run, kwargs={"port": port}, daemon=True).start()
    public.run(host="0.0.0.0", port=5000)
