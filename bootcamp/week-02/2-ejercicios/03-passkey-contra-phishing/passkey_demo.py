"""Simulación de passkeys para estudiar el protocolo. NO es una implementación de WebAuthn."""

import json
import secrets

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey


class Device:
    """El dispositivo del usuario: guarda una clave privada por dominio."""

    def __init__(self) -> None:
        self._keys: dict[str, Ed25519PrivateKey] = {}

    def register(self, origin: str):
        self._keys[origin] = Ed25519PrivateKey.generate()
        return self._keys[origin].public_key()

    def sign(self, origin: str, challenge: str) -> tuple[bytes, bytes]:
        """El navegador pone el origen real. Ni el sitio ni la persona lo eligen."""
        if origin not in self._keys:
            raise LookupError(f"No hay passkey para {origin}")
        client_data = json.dumps({"origin": origin, "challenge": challenge}).encode()
        return client_data, self._keys[origin].sign(client_data)

    def sign_carelessly(self, key_of: str, origin: str, challenge: str) -> tuple[bytes, bytes]:
        """Dispositivo defectuoso: usa la clave de un dominio estando en otro."""
        client_data = json.dumps({"origin": origin, "challenge": challenge}).encode()
        return client_data, self._keys[key_of].sign(client_data)


class Server:
    def __init__(self, origin: str) -> None:
        self.origin = origin
        self.public_key = None
        self.pending: set[str] = set()

    def new_challenge(self) -> str:
        challenge = secrets.token_urlsafe(32)
        self.pending.add(challenge)
        return challenge

    def login(self, client_data: bytes, signature: bytes) -> str:
        try:
            self.public_key.verify(signature, client_data)
        except InvalidSignature:
            return "RECHAZADO: firma inválida"
        data = json.loads(client_data)
        # Paso 3: rechaza si data["origin"] no es el origen de este servidor.
        if data["challenge"] not in self.pending:
            return "RECHAZADO: desafío desconocido"
        # Paso 4: el desafío debe servir una sola vez.
        return "ACEPTADO"


BANK = "https://banco.example"
FAKE = "https://banc0.example"

if __name__ == "__main__":
    device, bank = Device(), Server(BANK)
    bank.public_key = device.register(BANK)

    print("1. Inicio normal:      ", bank.login(*device.sign(BANK, bank.new_challenge())))

    try:
        device.sign(FAKE, bank.new_challenge())
    except LookupError as error:
        print("2. Phishing:           ", error)

    relayed = device.sign_carelessly(BANK, FAKE, bank.new_challenge())
    print("3. Origen equivocado:  ", bank.login(*relayed))

    captured = device.sign(BANK, bank.new_challenge())
    bank.login(*captured)
    print("4. Firma repetida:     ", bank.login(*captured))

    client_data, signature = device.sign(BANK, bank.new_challenge())
    altered = client_data.replace(b"banco", b"banca")
    print("5. Mensaje alterado:   ", bank.login(altered, signature))
