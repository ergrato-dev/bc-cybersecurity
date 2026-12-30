"""AES-GCM: alteración, contexto y repetición del nonce."""

import os

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def xor(a: bytes, b: bytes) -> bytes:
    return bytes(x ^ y for x, y in zip(a, b))


def try_decrypt(key: bytes, nonce: bytes, box: bytes, context: bytes) -> str:
    try:
        return AESGCM(key).decrypt(nonce, box, context).decode()
    except InvalidTag:
        return "RECHAZADO"


def tampering() -> None:
    key, nonce = AESGCM.generate_key(bit_length=256), os.urandom(12)
    box = AESGCM(key).encrypt(nonce, b"nota: 2.5", b"estudiante=81")
    print("Sin cambios:       ", try_decrypt(key, nonce, box, b"estudiante=81"))
    altered = bytes([box[0] ^ 1]) + box[1:]
    print("Un bit alterado:   ", try_decrypt(key, nonce, altered, b"estudiante=81"))
    print("Otro estudiante:   ", try_decrypt(key, nonce, box, b"estudiante=82"))


def nonce_reuse() -> None:
    """El atacante ve dos cifrados y conoce uno de los mensajes."""
    key, nonce = AESGCM.generate_key(bit_length=256), os.urandom(12)
    known = b"Buenos dias, el horario de hoy es normal."
    secret = b"La clave de la bodega es 7391-AZUL."
    box_known = AESGCM(key).encrypt(nonce, known, None)
    # Paso 4: aquí se repite el nonce. Cámbialo por os.urandom(12).
    box_secret = AESGCM(key).encrypt(nonce, secret, None)

    # El atacante no usa key en ningún momento:
    stream = xor(box_known, known)
    # Paso 3: recupera el mensaje secreto a partir de box_secret y stream.
    recovered = b""
    print("Recuperado sin la clave:", recovered[: len(secret)])


if __name__ == "__main__":
    tampering()
    nonce_reuse()
