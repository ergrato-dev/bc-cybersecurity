"""Cruza datos «anónimos» con una lista pública y mide el k-anonimato."""

import csv
from collections import Counter
from pathlib import Path

FOLDER = Path(__file__).parent
QUASI = ("nacimiento", "sexo", "municipio")


def read(name: str) -> list[dict]:
    with (FOLDER / name).open() as file:
        return list(csv.DictReader(file))


def generalize(row: dict) -> tuple:
    """Los cuasi-identificadores de una fila, con el detalle que se publicaría."""
    # Paso 4: reduce el detalle aquí.
    return tuple(row[field] for field in QUASI)


def reidentified(health: list[dict], public: list[dict]) -> list[tuple[str, str]]:
    """Personas de la lista pública que coinciden con UNA sola fila de salud."""
    # Paso 2: por cada persona, busca las filas de health con el mismo generalize(…).
    # Si hay exactamente una, agrega (nombre, diagnostico).
    return []


def smallest_group(health: list[dict]) -> int:
    """El k del conjunto: tamaño del grupo más pequeño."""
    # Paso 3: cuenta con Counter cuántas filas comparten cada generalize(…).
    return 0


if __name__ == "__main__":
    health, public = read("salud.csv"), read("torneo.csv")
    found = reidentified(health, public)
    print(f"Reidentificadas: {len(found)} de {len(public)}. k = {smallest_group(health)}")
    for name, illness in found[:3]:
        print(f"  {name}: {illness}")
