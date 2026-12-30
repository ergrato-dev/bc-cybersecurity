"""Tres sitios (puerto 5000) que incluyen el píxel de un rastreador (puerto 5001)."""

import hashlib
import secrets
import threading
from collections import defaultdict

from flask import Flask, jsonify, make_response, request

sites = Flask("sitios")
tracker = Flask("rastreador")
tracker.json.ensure_ascii = False
VISITS: dict[str, list[str]] = defaultdict(list)
PAGES = {"noticias": "Noticias del día", "tienda": "Pañales en oferta", "salud": "Síntomas del embarazo"}


@sites.get("/<name>")
def page(name: str):
    return f'<h1>{PAGES.get(name, "No existe")}</h1><img src="http://localhost:5001/pixel" width="1" height="1">'


def fingerprint() -> str:
    """Identifica sin cookies, con lo que el navegador envía siempre."""
    # Paso 4: une con "|" request.remote_addr y las cabeceras User-Agent y
    # Accept-Language. Devuelve los primeros 12 caracteres de su SHA-256.
    return "sin-huella"


@tracker.get("/pixel")
def pixel():
    visitor = request.cookies.get("id") or secrets.token_hex(4)
    VISITS[visitor].append(request.headers.get("Referer", "?"))
    VISITS["huella " + fingerprint()].append(request.headers.get("Referer", "?"))
    response = make_response("", 200)
    response.set_cookie("id", visitor, max_age=365 * 24 * 3600)
    return response


@tracker.get("/perfiles")
def profiles():
    return jsonify(VISITS)


if __name__ == "__main__":
    threading.Thread(target=tracker.run, kwargs={"host": "0.0.0.0", "port": 5001}, daemon=True).start()
    sites.run(host="0.0.0.0", port=5000)
