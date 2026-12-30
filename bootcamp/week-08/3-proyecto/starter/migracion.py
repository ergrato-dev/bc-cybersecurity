"""Ordena un inventario criptográfico por urgencia de migración poscuántica."""

import json
import sys
from pathlib import Path

# Shor los rompe. AES-256, SHA-256 y los algoritmos de FIPS 203, 204 y 205 no están aquí.
VULNERABLE = ("RSA", "DH", "ECDH", "ECDSA", "X25519", "ED25519")
ORDER = ["urgente", "planificar", "vigente"]


def is_vulnerable(algorithm: str) -> bool:
    """Lista: un híbrido con ML-KEM resiste aunque incluya X25519."""
    name = algorithm.upper()
    return "MLKEM" not in name.replace("-", "") and name.split("-")[0] in VULNERABLE


def classify(item: dict, horizon: int) -> str:
    """item: {"nombre", "algoritmo", "uso", "anios_util", "anios_migrar"}.

    uso es "confidencialidad" o "firma". anios_util es cuánto debe durar el secreto
    o la validez de la firma. horizon son los años hasta una máquina cuántica útil.
    """
    # TODO 9: "vigente" si no es vulnerable.
    # TODO 10: confidencialidad: "urgente" si anios_util + anios_migrar > horizon.
    #          Lo que se captura hoy se podrá leer después.
    # TODO 11: firma: "urgente" si anios_util > horizon (debe valer cuando exista la
    #          máquina) o si anios_migrar > horizon (no se alcanza a cambiar).
    # TODO 12: en los demás casos, "planificar".
    return ""


def plan(items: list[dict], horizon: int) -> list[tuple[str, str]]:
    """Lista: (clasificación, nombre), de lo más urgente a lo vigente."""
    result = [(classify(item, horizon), item["nombre"]) for item in items]
    return sorted(result, key=lambda row: ORDER.index(row[0]))


if __name__ == "__main__":
    inventory = json.loads(Path(sys.argv[1]).read_text())
    for level, name in plan(inventory, int(sys.argv[2])):
        print(f"{level:<11} {name}")
