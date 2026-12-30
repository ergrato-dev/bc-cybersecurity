"""Decide si un objetivo está autorizado. No se conecta a nada: solo compara."""

import json
from datetime import datetime
from fnmatch import fnmatchcase
from ipaddress import ip_address, ip_network
from pathlib import Path

SCOPE = json.loads((Path(__file__).parent / "alcance.json").read_text())


def matches(target: str, rule: str) -> bool:
    """¿El objetivo corresponde a la regla? Acepta IP, red y nombre con *."""
    try:
        return ip_address(target) in ip_network(rule)
    except ValueError:
        return fnmatchcase(target.lower(), rule)


def authorized(target: str, moment: datetime) -> bool:
    # Paso 3: fuera de la ventana, no. Excluido, no. Incluido, sí. Lo demás, no.
    return True


if __name__ == "__main__":
    inside, late = "2026-12-02T02:00:00-05:00", "2026-12-02T12:00:00+00:00"
    cases = [
        ("192.0.2.5", inside, True), ("192.0.2.10", inside, False), ("192.0.2.40", inside, False),
        ("catalogo.example", inside, True), ("www.catalogo.example", inside, False),
        ("api.pruebas.example", inside, True), ("pagos.pruebas.example", inside, False),
        ("PAGOS.pruebas.example", inside, False), ("catalogo.example", "2026-12-06T02:00:00-05:00", False),
        ("catalogo.example", late, True),
    ]
    for target, moment, expected in cases:
        result = authorized(target, datetime.fromisoformat(moment))
        print(f"{'bien ' if result == expected else 'FALLA'} {target:24} {moment}  autorizado={result}")
