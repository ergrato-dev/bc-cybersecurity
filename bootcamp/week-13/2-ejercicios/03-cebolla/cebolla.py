"""Modelo del enrutamiento por capas de Tor. Didáctico: no da anonimato real."""

import json

from cryptography.fernet import Fernet

RELAYS = ["entrada", "intermedio", "salida"]
KEYS = {name: Fernet.generate_key() for name in RELAYS}


def wrap(message: str, destination: str) -> bytes:
    """Cifra desde adentro hacia afuera: primero para la salida, al final para la entrada."""
    packet = json.dumps({"siguiente": destination, "datos": message}).encode()
    # Paso 2: recorre RELAYS al revés. Cifra packet con la clave de cada nodo y, salvo
    # en la entrada, envuélvelo en un JSON {"siguiente": nodo, "datos": packet.decode()}.
    return packet


def peel(relay: str, packet: bytes) -> tuple[str, bytes]:
    """Quita la capa de un nodo. Devuelve el siguiente destino y lo que se le envía."""
    layer = json.loads(Fernet(KEYS[relay]).decrypt(packet))
    return layer["siguiente"], layer["datos"].encode()


def travel(packet: bytes) -> None:
    previous, current = "tu equipo", RELAYS[0]
    while current in RELAYS:
        following, inside = peel(current, packet)
        print(f"{current:10} recibe de {previous:10} y envía a {following:14} | ve: {inside[:44].decode()}")
        previous, current, packet = current, following, inside


if __name__ == "__main__":
    travel(wrap("hola, soy una consulta", "sitio.example"))
