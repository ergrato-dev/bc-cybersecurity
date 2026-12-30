"""Comprueba desde una red que solo respondan los puertos de la política. No la modifiques."""

import json
import socket
import sys
from pathlib import Path

PORTS = (22, 80, 443, 5432, 8080)


def reachable(port: int) -> bool:
    try:
        with socket.create_connection(("servidor", port), timeout=2):
            return True
    except OSError:
        return False


if __name__ == "__main__":
    network = sys.argv[1]
    allowed = json.loads(Path(__file__).with_name("politica.json").read_text())[network]
    failures = 0
    for port in PORTS:
        actual, expected = reachable(port), port in allowed
        failures += actual != expected
        print(f"{network} {port:>5} {'abierto' if actual else 'cerrado'} {'' if actual == expected else '<-- no cumple'}")
    print(f"{failures} accesos no cumplen" if failures else "Cumple la política")
    sys.exit(bool(failures))
