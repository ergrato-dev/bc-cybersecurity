"""Análisis de un registro de eventos. Completa los TODO.

Uso: python detector.py eventos.jsonl
"""

import hashlib
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path


def load(text: str) -> list[dict]:
    """Un evento por línea, con momento convertido a fecha."""
    events = [json.loads(line) for line in text.splitlines()]
    return [{**event, "momento": datetime.fromisoformat(event["momento"])} for event in events]


def chained_hash(previous: str, event: dict) -> str:
    """Listo: SHA-256 del hash anterior y de los campos del evento, sin su propio hash."""
    fields = {key: value for key, value in event.items() if key != "hash"}
    fields["momento"] = fields["momento"].isoformat()
    return hashlib.sha256((previous + json.dumps(fields, sort_keys=True)).encode()).hexdigest()


def first_broken(events: list[dict]) -> int | None:
    """Posición del primer evento cuyo hash no corresponde, o None si la cadena está íntegra."""
    # TODO 1: el hash anterior al primer evento es "".
    return None


def burst(events: list[dict], field: str, limit: int, minutes: int) -> bool:
    """¿Alguna ventana de minutes contiene al menos limit valores distintos de field?

    Los eventos vienen ordenados por momento. Una ventana empieza en un evento e incluye
    los que ocurren hasta minutes después, contando el límite.
    """
    # TODO 2: prueba cada evento como inicio de la ventana.
    # Un recorrido cuadrático basta aquí; con millones de eventos se usa una ventana deslizante.
    return False


def group(events: list[dict], field: str) -> dict[str, list[dict]]:
    """Listo: eventos agrupados por el valor de un campo, en el mismo orden."""
    groups: dict[str, list[dict]] = {}
    for event in events:
        groups.setdefault(event[field], []).append(event)
    return groups


def brute_force(events: list[dict]) -> set[str]:
    """Usuarios con 10 o más login fallidos en 5 minutos."""
    # TODO 3: filtra, agrupa por usuario y usa burst con field="hash", que nunca se repite.
    return set()


def spraying(events: list[dict]) -> set[str]:
    """IP con login fallidos de 10 o más usuarios distintos en 10 minutos."""
    # TODO 4
    return set()


def enumeration(events: list[dict]) -> set[str]:
    """IP que ven con éxito 20 o más objetos distintos en 5 minutos."""
    # TODO 5
    return set()


def compromised(events: list[dict], ips: set[str]) -> set[str]:
    """Usuarios con login exitoso desde esas IP."""
    # TODO 6
    return set()


def affected(events: list[dict], ips: set[str]) -> set[str]:
    """Objetos vistos o exportados con éxito desde esas IP."""
    # TODO 7
    return set()


def main(path: Path) -> None:
    events = load(path.read_text())
    broken = first_broken(events)
    print("Cadena:", "íntegra" if broken is None else f"rota en el evento {broken}")
    print("Fuerza bruta contra:", sorted(brute_force(events)))
    print("Rociado desde:", sorted(spraying(events)))
    print("Recorrido desde:", sorted(enumeration(events)))
    suspects = spraying(events) | enumeration(events)
    print("Cuentas comprometidas:", sorted(compromised(events, suspects)))
    print("Registros afectados:", len(affected(events, suspects)))
    print("\nActividad de los sospechosos (primeros 5 y últimos 5):")
    timeline = [event for event in events if event["ip"] in suspects]
    for event in timeline[:5] + timeline[-5:]:
        print(f"  {event['momento']:%H:%M:%S} {event['ip']:15} {event['usuario']:8} {event['accion']:9} {event['objeto']:8} {event['resultado']}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
