"""Foro vulnerable a XSS a propósito. Úsalo solo en el laboratorio."""

from flask import Flask, redirect, render_template_string, request, send_from_directory

app = Flask(__name__)
comments = ["Bienvenidos al foro"]
stolen: list[str] = []

PAGE = """<!doctype html><html lang="es"><title>Foro</title>
<h1>Foro</h1><p id="saludo"></p>
<form method="post" action="/comentar"><input name="texto" aria-label="Comentario"><button>Comentar</button></form>
<ul>{% for text in comments %}<li>{{ text|safe }}</li>{% endfor %}</ul>
<script src="/saludo.js"></script></html>"""


@app.get("/")
def home():
    response = app.make_response(render_template_string(PAGE, comments=comments))
    # Paso 5: esta cookie se puede leer desde JavaScript.
    response.set_cookie("sesion", "secreta-81")
    return response


@app.post("/comentar")
def comment():
    comments.append(request.form["texto"])
    return redirect("/")


@app.get("/buscar")
def search():
    # Paso 3: HTML armado a mano con un dato de la URL.
    return f"<!doctype html><html lang='es'><p>Sin resultados para {request.args.get('q', '')}</p></html>"


@app.get("/saludo.js")
def script():
    return send_from_directory(app.root_path, "saludo.js")


@app.get("/robo")
def steal():
    """Simula el servidor del atacante."""
    stolen.append(request.args.get("dato", ""))
    print("EL ATACANTE RECIBIÓ:", stolen[-1], flush=True)
    return "", 204


# Paso 6: agrega aquí la cabecera Content-Security-Policy con @app.after_request.

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
