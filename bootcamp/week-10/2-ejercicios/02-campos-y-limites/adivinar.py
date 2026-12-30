"""Prueba códigos contra el laboratorio local hasta acertar o ser frenado."""

import http.client
import json
import time

if __name__ == "__main__":
    connection = http.client.HTTPConnection("localhost", 5000)
    started = time.perf_counter()
    for number in range(10_000):
        code = f"{number:04}"
        connection.request("POST", "/recuperar", json.dumps({"codigo": code}), {"Content-Type": "application/json"})
        response = connection.getresponse()
        response.read()
        if response.status != 400:
            break
    seconds = time.perf_counter() - started
    print(f"Código {code}: respuesta {response.status} tras {number + 1} intentos en {seconds:.1f} s")
