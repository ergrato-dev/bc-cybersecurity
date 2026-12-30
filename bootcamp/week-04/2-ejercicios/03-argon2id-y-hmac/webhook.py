"""Verificación de avisos de pago con HMAC. Contiene fallas puestas a propósito."""

import hashlib
import hmac
import json

KEY = b"clave-de-practica-no-usar-en-produccion"


def sign(body: bytes, timestamp: int) -> str:
    """El servicio de pagos firma la hora y el cuerpo exacto."""
    return hmac.new(KEY, f"{timestamp}.".encode() + body, hashlib.sha256).hexdigest()


def accept(body: bytes, timestamp: int, tag: str, now: int, seen: set[str]) -> str:
    """Decide si el aviso es auténtico, reciente y nuevo."""
    expected = sign(body, timestamp)
    # Paso 4: reemplaza la siguiente línea por la comparación en tiempo constante.
    if not tag:
        return "RECHAZADO: sin firma"
    # Paso 5a: rechaza con "RECHAZADO: vencido" si pasaron más de 300 segundos.
    # Paso 5b: rechaza con "RECHAZADO: repetido" si tag ya está en seen; si no, agrégalo.
    return "ACEPTADO"


if __name__ == "__main__":
    body = json.dumps({"pedido": 81, "valor": 50000, "estado": "aprobado"}).encode()
    tag = sign(body, 1000)
    seen: set[str] = set()
    print("1. Aviso auténtico:  ", accept(body, 1000, tag, 1010, seen))
    print("2. Valor alterado:   ", accept(body.replace(b"50000", b"90000"), 1000, tag, 1010, seen))
    print("3. Firma inventada:  ", accept(body, 1000, "0" * 64, 1010, seen))
    print("4. Aviso repetido:   ", accept(body, 1000, tag, 1020, seen))
    print("5. Aviso de hace 1 h:", accept(body, 1000, tag, 4600, set()))
