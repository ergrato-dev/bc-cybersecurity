"""Instalador de actualizaciones firmadas. Contiene fallas puestas a propósito."""

import json

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey

VENDOR = Ed25519PrivateKey.generate()
TRUSTED = VENDOR.public_key()  # Viene dentro del programa ya instalado.
INSTALLED = 7


def package(private: Ed25519PrivateKey, version: int, code: str) -> dict:
    body = json.dumps({"version": version, "code": code}).encode()
    return {
        "body": body,
        "signature": private.sign(body),
        "public_key": private.public_key().public_bytes_raw(),
    }


def install(update: dict) -> str:
    # Paso 5: esta clave viene en el mismo paquete. ¿Quién la eligió?
    public = Ed25519PublicKey.from_public_bytes(update["public_key"])
    try:
        public.verify(update["signature"], update["body"])
    except InvalidSignature:
        # Paso 4: aquí falta rechazar con "RECHAZADO: firma inválida".
        pass
    content = json.loads(update["body"])
    # Paso 6: rechaza con "RECHAZADO: versión antigua" si no supera a INSTALLED.
    return f"INSTALADO: {content['code']}"


if __name__ == "__main__":
    good = package(VENDOR, 8, "mejoras")
    altered = good | {"body": good["body"].replace(b"mejoras", b"virus!!")}
    print("1. Auténtica:        ", install(good))
    print("2. Alterada:         ", install(altered))
    print("3. Firmada por otro: ", install(package(Ed25519PrivateKey.generate(), 9, "virus")))
    print("4. Versión vieja:    ", install(package(VENDOR, 5, "falla conocida")))
