"""Evalúa políticas de permisos con las reglas comunes de la nube. Servicios inventados."""

import json
from fnmatch import fnmatchcase
from pathlib import Path

POLICIES = json.loads((Path(__file__).parent / "politicas.json").read_text())
ESCALATION = ("identidad:CrearUsuario", "identidad:CambiarPolitica", "computo:AsignarRol")


def matches(statement: dict, action: str, resource: str) -> bool:
    """¿La declaración habla de esta acción y este recurso? El * vale por cualquier texto."""
    return fnmatchcase(action, statement["Action"]) and fnmatchcase(resource, statement["Resource"])


def allowed(statements: list[dict], action: str, resource: str) -> bool:
    # Paso 2: negado por defecto; un Deny que coincida gana a cualquier Allow.
    return False


def risks(statements: list[dict]) -> list[str]:
    """Avisos sobre las declaraciones Allow."""
    found = []
    # Paso 4: avisa si Action es "*", si Resource es "*" y si la declaración permite
    # alguna acción de ESCALATION.
    return found


if __name__ == "__main__":
    questions = [
        ("informes", "almacen:Leer", "facturas/2026/11.csv"),
        ("informes", "almacen:Leer", "facturas/2025/11.csv"),
        ("informes", "almacen:Escribir", "facturas/2026/11.csv"),
        ("respaldo", "almacen:Escribir", "copias/lunes.tar"),
        ("respaldo", "almacen:Borrar", "copias/lunes.tar"),
        ("temporal", "almacen:Borrar", "copias/lunes.tar"),
        ("soporte", "almacen:Leer", "facturas/2026/11.csv"),
    ]
    for role, action, resource in questions:
        print(f"{'sí' if allowed(POLICIES[role], action, resource) else 'no'}  {role:9} {action:17} {resource}")
    for role, statements in POLICIES.items():
        print(f"{role}: {risks(statements) or 'sin avisos'}")
