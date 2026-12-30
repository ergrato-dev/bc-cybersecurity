"""Almacén de contraseñas con migración. Completa los TODO; no cambies las firmas."""

import hashlib

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError


def legacy_hash(password: str) -> str:
    """Esquema heredado: rápido y sin sal. Solo existe para poder migrar."""
    return hashlib.sha256(password.encode()).hexdigest()


class CredentialStore:
    """users tiene la forma {"ana": {"scheme": "argon2", "hash": "..."}}."""

    def __init__(self, users: dict[str, dict[str, str]] | None = None, hasher=None) -> None:
        self.users = users if users is not None else {}
        self.hasher = hasher or PasswordHasher(memory_cost=19456, time_cost=2, parallelism=1)

    def register(self, username: str, password: str) -> None:
        # TODO 1: ValueError si ya existe; si no, guarda con esquema "argon2".
        pass

    def wrap_legacy(self) -> int:
        # TODO 2: a cada "sha256" aplícale Argon2id sobre el hash heredado
        # y cambia el esquema a "argon2-sha256". Devuelve cuántos cambió.
        return 0

    def verify(self, username: str, password: str) -> bool:
        user = self.users.get(username)
        if user is None or user["scheme"] not in ("argon2", "argon2-sha256"):
            return False
        # TODO 3: elige qué comprobar: la clave, o legacy_hash(clave) si está envuelta.
        # TODO 4: devuelve False si hasher.verify lanza VerifyMismatchError.
        # TODO 5: si estaba envuelta o check_needs_rehash lo indica, guarda
        # un hash nuevo de la clave con esquema "argon2".
        return False
