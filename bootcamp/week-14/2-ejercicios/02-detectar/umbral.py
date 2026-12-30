"""Prueba umbrales de una regla: demasiados errores de una misma IP."""

import re
from collections import Counter
from pathlib import Path

ATTACKERS = {"203.0.113.77", "198.51.100.23"}
PATTERN = re.compile(r'^(\S+) .*?" (\d{3}) ')


def alerts(text: str, threshold: int) -> set[str]:
    """IP con al menos threshold respuestas 401 o 404 en el día."""
    # Paso 4: con PATTERN.match(line).groups() obtienes (ip, código).
    return set()


if __name__ == "__main__":
    text = Path("acceso.log").read_text()
    print("umbral  alertas  precisión  cobertura")
    for threshold in (1, 5, 12, 50, 100, 200):
        found = alerts(text, threshold)
        hits = len(found & ATTACKERS)
        precision = f"{hits / len(found):.0%}" if found else "-"
        print(f"{threshold:6} {len(found):8} {precision:>10} {hits / len(ATTACKERS):>10.0%}")
