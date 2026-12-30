"""Calcula la puntuación base CVSS 3.1 a partir de un vector."""

import math
import sys

AV = {"N": 0.85, "A": 0.62, "L": 0.55, "P": 0.2}
AC = {"L": 0.77, "H": 0.44}
PR = {"N": 0.85, "L": 0.62, "H": 0.27}
PR_CHANGED = {"N": 0.85, "L": 0.68, "H": 0.5}  # Cuando S:C
UI = {"N": 0.85, "R": 0.62}
CIA = {"H": 0.56, "L": 0.22, "N": 0.0}


def parse(vector: str) -> dict[str, str]:
    """'CVSS:3.1/AV:N/AC:L…' -> {'AV': 'N', 'AC': 'L', …}"""
    return dict(part.split(":") for part in vector.split("/") if not part.startswith("CVSS"))


def round_up(value: float) -> float:
    """Redondea hacia arriba a un decimal, como pide la especificación."""
    return math.ceil(round(value * 100_000) / 10_000) / 10


def score(vector: str) -> float:
    m = parse(vector)
    changed = m["S"] == "C"
    # Paso 2: ¿cuánto del sistema queda SIN daño? Multiplica (1 - C)(1 - I)(1 - A).
    damage = 1 - ...
    impact = 7.52 * (damage - 0.029) - 3.25 * (damage - 0.02) ** 15 if changed else 6.42 * damage
    # Paso 2: 8.22 por AV, AC, PR y UI. Usa PR_CHANGED si changed.
    exploitability = 8.22 * ...
    if impact <= 0:
        return 0.0
    return round_up(min((1.08 if changed else 1) * (impact + exploitability), 10))


def severity(value: float) -> str:
    # Paso 4: ninguna, baja, media, alta o crítica, según la tabla de la teoría.
    return "?"


if __name__ == "__main__":
    for argument in sys.argv[1:]:
        value = score(argument)
        print(f"{value:4}  {severity(value):8}  {argument}")
