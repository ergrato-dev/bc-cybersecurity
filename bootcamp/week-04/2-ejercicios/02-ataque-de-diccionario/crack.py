"""Compara un ataque de diccionario contra hashes sin sal, con sal y lentos.

Todos los usuarios y contraseñas son inventados y se generan aquí mismo.
"""

import hashlib
import secrets
import time

USERS = {"ana": "dragon", "luis": "dragon", "eva": "Futbol2026", "raul": secrets.token_urlsafe(16)}
WORDS = ["123456", "password", "colombia", "dragon", "futbol", "princesa", "mariposa", "bogota"]


def candidates() -> list[str]:
    """Diccionario más algunas reglas de variación."""
    result = []
    for word in WORDS:
        result += [word, word.capitalize(), word + "1", word.capitalize() + "1!"]
        # Paso 3: agrega la regla "palabra con mayúscula inicial + año", de 2020 a 2026.
    return result


def fast(password: str, salt: bytes = b"") -> bytes:
    return hashlib.sha256(salt + password.encode()).digest()


def slow(password: str, salt: bytes) -> bytes:
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)


def attack_unsalted(table: dict[str, bytes]) -> tuple[dict[str, str], int]:
    """Calcula cada candidata UNA vez y la busca en toda la tabla."""
    lookup = {fast(word): word for word in candidates()}
    found = {user: lookup[value] for user, value in table.items() if value in lookup}
    return found, len(lookup)


def attack_salted(table, function) -> tuple[dict[str, str], int]:
    """Con sal hay que repetir el trabajo para cada usuario."""
    found, computed = {}, 0
    for user, (salt, value) in table.items():
        for word in candidates():
            computed += 1
            if function(word, salt) == value:
                found[user] = word
                break
    return found, computed


def report(title: str, started: float, found: dict[str, str], computed: int) -> None:
    seconds = time.perf_counter() - started
    print(f"\n{title}\n  recuperadas: {found}\n  hashes: {computed}   por hash: {seconds / computed * 1e6:,.1f} µs")


if __name__ == "__main__":
    unsalted = {user: fast(password) for user, password in USERS.items()}
    print("¿ana y luis tienen el mismo hash sin sal?", unsalted["ana"] == unsalted["luis"])
    started = time.perf_counter()
    report("SHA-256 sin sal", started, *attack_unsalted(unsalted))

    for title, function in (("SHA-256 con sal", fast), ("scrypt con sal", slow)):
        table = {}
        for user, password in USERS.items():
            salt = secrets.token_bytes(16)
            table[user] = (salt, function(password, salt))
        if title.startswith("SHA"):
            print("\n¿ana y luis tienen el mismo hash con sal?", table["ana"][1] == table["luis"][1])
        started = time.perf_counter()
        report(title, started, *attack_salted(table, function))
