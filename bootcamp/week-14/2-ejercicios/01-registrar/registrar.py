"""Registro de inicios de sesión con tres errores puestos a propósito."""

import sys
from datetime import UTC, datetime
from pathlib import Path

LOG = Path("/tmp/acceso.log")
PASSWORDS = {"ana": "clave-de-laboratorio"}


def record(user: str, password: str, ip: str, success: bool) -> None:
    moment = datetime.now(UTC).isoformat(timespec="seconds")
    result = "exito" if success else "fallo"
    # Paso 3: escribe un objeto JSON por línea, sin la contraseña.
    line = f"{moment} login usuario={user} clave={password} ip={ip} resultado={result}"
    with LOG.open("a") as file:
        file.write(line + "\n")


def login(user: str, password: str, ip: str) -> bool:
    success = PASSWORDS.get(user) == password
    record(user, password, ip, success)
    return success


if __name__ == "__main__":
    login(sys.argv[1], sys.argv[2], sys.argv[3])
