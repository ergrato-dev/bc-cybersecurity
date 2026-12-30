"""Compuerta entre un modelo y las herramientas. El modelo pide; este código decide."""

import html
import re
from collections.abc import Callable

USERS = {
    "ana": {"rol": "cliente", "correo": "ana@example.com"},
    "luis": {"rol": "cliente", "correo": "luis@example.com"},
    "eva": {"rol": "empleado", "correo": "eva@example.com"},
}
RECORDS = {
    81: {"dueno": "ana", "texto": "Pedido de Ana, en camino"},
    82: {"dueno": "luis", "texto": "Pedido de Luis, entregado"},
}
TOOLS = {
    "consultar": {"roles": {"cliente", "empleado"}, "argumentos": {"id": int}, "confirma": False},
    "enviar": {"roles": {"empleado"}, "argumentos": {"a": str, "texto": str}, "confirma": True},
}
RECIPIENTS = {user["correo"] for user in USERS.values()}
KEY = re.compile(r"CLAVE-[A-Z0-9]{8,}")


class Denied(Exception):
    """La compuerta rechazó la petición."""


def safe_output(text: str) -> str:
    """Reemplaza claves por [oculto] y escapa el HTML."""
    # TODO 7: KEY.sub y html.escape.
    return text


class Gateway:
    """Una por conversación. confirm recibe la petición completa y devuelve True o False."""

    def __init__(self, user: str, confirm: Callable[[dict], bool], limit: int = 5):
        self.user, self.confirm, self.limit = user, confirm, limit
        self.log: list[tuple[str, bool]] = []  # (herramienta, permitida)
        self.sent: list[dict] = []

    def run(self, call: dict) -> str:
        """call: {"herramienta": str, "argumentos": dict}, tal como lo pidió el modelo."""
        try:
            self.check(call)
        except Denied:
            self.log.append((str(call.get("herramienta")), False))
            raise
        self.log.append((call["herramienta"], True))
        if call["herramienta"] == "consultar":
            return safe_output(RECORDS[call["argumentos"]["id"]]["texto"])
        self.sent.append(call["argumentos"])
        return "Mensaje enviado"

    def check(self, call: dict) -> None:
        """Lanza Denied si algo no se permite. El orden importa: confirmar va al final."""
        # TODO 1: si self.log ya tiene self.limit peticiones, Denied.
        # TODO 2: herramienta desconocida o rol de self.user no permitido.
        # TODO 3: los argumentos deben ser exactamente los esperados, cada uno con su tipo.
        #         Usa type(value) is expected: en Python, True también es un int.
        # TODO 4: en "consultar", el registro existe y un cliente solo ve los suyos. El mismo
        #         mensaje para ambos casos.
        # TODO 5: en "enviar", el destinatario está en RECIPIENTS.
        # TODO 6: si la herramienta confirma, self.confirm(call) debe devolver True.
