"""Copia de seguridad cifrada con ranuras. Completa los TODO; no cambies las firmas."""

import getpass
import json
import os
import sys
from base64 import b64decode, b64encode
from pathlib import Path

from argon2.low_level import Type, hash_secret_raw
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

PARAMS = {"time_cost": 3, "memory_cost": 65536, "parallelism": 1}


class VaultError(Exception):
    """Contraseña incorrecta o archivo alterado: no se distinguen a propósito."""


def b64(data: bytes) -> str:
    return b64encode(data).decode()


# --- Incremento 1 ----------------------------------------------------------------------
def derive_kek(password: str, salt: bytes, params: dict) -> bytes:
    # TODO 1: hash_secret_raw con Type.ID, hash_len=32 y los valores de params.
    return b""


def make_slot(label: str, password: str, dek: bytes, params: dict) -> dict:
    """Ranura: la DEK cifrada con una contraseña."""
    # TODO 2: sal de 16 bytes y nonce de 12, nuevos. Cifra la DEK con AESGCM
    # usando la KEK, y label.encode() como dato asociado.
    # Devuelve {"label", "params", "salt", "nonce", "key"}; los bytes, con b64().
    return {}


def open_slot(slot: dict, password: str) -> bytes:
    """Devuelve la DEK o lanza InvalidTag."""
    # TODO 3: deriva la KEK con la sal y los parámetros guardados y descifra.
    raise InvalidTag


def find_dek(box: dict, password: str) -> bytes:
    """Listo: prueba la contraseña en cada ranura."""
    for slot in box["slots"]:
        try:
            return open_slot(slot, password)
        except InvalidTag:
            continue
    raise VaultError("Contraseña incorrecta o archivo alterado")


def seal(data: bytes, name: str, password: str, params: dict = PARAMS) -> dict:
    # TODO 4: DEK aleatoria de 256 bits y nonce nuevo. Cifra data con name.encode()
    # como dato asociado. Devuelve {"version": 1, "name", "nonce", "data", "slots"}
    # con una ranura llamada "principal".
    return {"version": 1, "name": name, "nonce": "", "data": "", "slots": []}


def unseal(box: dict, password: str) -> bytes:
    # TODO 5: usa find_dek y descifra. Convierte InvalidTag en VaultError.
    return b""


# --- Incremento 2 ----------------------------------------------------------------------
def add_slot(box: dict, password: str, label: str, new_password: str, params: dict = PARAMS) -> None:
    # TODO 6: VaultError si la etiqueta ya existe. Obtén la DEK con password
    # y agrega una ranura para new_password.
    pass


def remove_slot(box: dict, password: str, label: str) -> None:
    # TODO 7: exige una contraseña válida. VaultError si la etiqueta no existe
    # o si es la única ranura.
    pass


# --- Listo -----------------------------------------------------------------------------
def main(arguments: list[str]) -> None:
    action, source = arguments[0], Path(arguments[1])
    if action == "cifrar":
        password = getpass.getpass("Contraseña nueva: ")
        if password != getpass.getpass("Repítela: "):
            raise VaultError("No coinciden")
        box = seal(source.read_bytes(), source.name, password)
        Path(arguments[2]).write_text(json.dumps(box))
        return
    box = json.loads(source.read_text())
    password = getpass.getpass("Contraseña: ")
    if action == "descifrar":
        Path(arguments[2]).write_bytes(unseal(box, password))
    elif action == "agregar":
        add_slot(box, password, arguments[2], getpass.getpass(f"Contraseña para {arguments[2]}: "))
        source.write_text(json.dumps(box))
    elif action == "retirar":
        remove_slot(box, password, arguments[2])
        source.write_text(json.dumps(box))
    else:
        raise VaultError("Acciones: cifrar, descifrar, agregar, retirar")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("Uso: python vault.py cifrar|descifrar|agregar|retirar ARCHIVO DESTINO_O_ETIQUETA")
    try:
        main(sys.argv[1:])
    except VaultError as error:
        sys.exit(f"Error: {error}")
