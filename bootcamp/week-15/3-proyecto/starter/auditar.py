"""Auditor de despliegues de Docker Compose. Completa los TODO.

Uso: docker compose config --no-path-resolution --format json > compose.json (en tu terminal)
     python auditar.py compose.json
"""

import json
import re
import sys
from pathlib import Path

SECRET_NAME = re.compile(r"CLAVE|PASSWORD|SECRET|TOKEN", re.IGNORECASE)


def audit_service(service: dict) -> set[str]:
    """Códigos de los problemas de un servicio. Un campo ausente equivale a no protegido."""
    problems = set()
    # Ejemplo resuelto:
    if service.get("privileged"):
        problems.add("privilegiado")
    # TODO 1  "socket-docker": algún volumen con source que termine en docker.sock.
    # TODO 2  "root": user ausente, "root" o "0", también con grupo ("0:0").
    # TODO 3  "capacidades": cap_drop no incluye "ALL".
    # TODO 4  "escalada": security_opt no incluye "no-new-privileges:true".
    # TODO 5  "escritura": read_only no es verdadero.
    # TODO 6  "memoria": no hay mem_limit.
    # TODO 7  "version": la imagen no tiene etiqueta ni resumen (@sha256:), o usa latest.
    #         Cuidado: en registro:5000/api los dos puntos son del puerto.
    # TODO 8  "puerto-publico": algún puerto sin host_ip igual a "127.0.0.1".
    # TODO 9  "secreto-en-entorno": una variable cuyo nombre coincide con SECRET_NAME.
    #         Se aceptan las que terminan en _FILE: solo indican dónde está el archivo.
    return problems


def audit(config: dict) -> dict[str, set[str]]:
    """Servicios con problemas."""
    found = {name: audit_service(service) for name, service in config["services"].items()}
    return {name: problems for name, problems in found.items() if problems}


if __name__ == "__main__":
    result = audit(json.loads(Path(sys.argv[1]).read_text()))
    for name, problems in result.items():
        print(f"{name}: {', '.join(sorted(problems))}")
    print("Sin hallazgos" if not result else f"{sum(map(len, result.values()))} hallazgos")
    sys.exit(bool(result))
