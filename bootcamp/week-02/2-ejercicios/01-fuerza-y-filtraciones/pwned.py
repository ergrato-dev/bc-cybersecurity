"""Consulta si una clave de prueba aparece en filtraciones, sin enviarla completa.

Usa la API pública Pwned Passwords. NO escribas aquí tus claves reales.
"""

import hashlib
import sys
import urllib.request

API = "https://api.pwnedpasswords.com/range/"


def split_hash(password: str) -> tuple[str, str]:
    """Devuelve (prefijo de 5, resto) del SHA-1 en hexadecimal y mayúsculas."""
    digest = hashlib.sha1(password.encode(), usedforsecurity=False).hexdigest().upper()
    # Paso 4: completa. El prefijo son los 5 primeros caracteres; el resto, los otros 35.
    return "", ""


def count_in_response(suffix: str, body: str) -> int:
    """Busca el final en la respuesta. Cada línea tiene la forma FINAL:VECES."""
    for line in body.splitlines():
        candidate, _, count = line.partition(":")
        if candidate == suffix:
            return int(count)
    return 0


def times_leaked(password: str) -> int:
    prefix, suffix = split_hash(password)
    if len(prefix) != 5 or len(suffix) != 35:
        raise SystemExit("Completa split_hash antes de consultar.")
    print(f"Se envía: {prefix}   Se queda en tu equipo: {suffix}")
    # Add-Padding agrega líneas falsas para que el tamaño de la respuesta no dé pistas.
    request = urllib.request.Request(
        API + prefix, headers={"Add-Padding": "true", "User-Agent": "practica-educativa"}
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        return count_in_response(suffix, response.read().decode())


if __name__ == "__main__":
    for password in sys.argv[1:] or ["Password1!"]:
        print(f"{password!r}: {times_leaked(password):,} apariciones")
