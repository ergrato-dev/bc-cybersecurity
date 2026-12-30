"""TOTP (RFC 6238) con la biblioteca estándar, para entender cómo se calcula."""

import base64
import hashlib
import hmac
import struct
import time

STEP = 30


def hotp(secret: bytes, counter: int, digits: int = 6) -> str:
    """Código para un contador dado (RFC 4226)."""
    message = struct.pack(">Q", counter)  # contador en 8 bytes
    mac = hmac.new(secret, message, hashlib.sha1).digest()  # 20 bytes
    offset = mac[-1] & 0x0F  # el último medio byte indica dónde cortar
    number = struct.unpack(">I", mac[offset : offset + 4])[0] & 0x7FFFFFFF
    # Paso 2: conserva solo los últimos digits dígitos. Pista: módulo.
    code = number
    return str(code).zfill(digits)


def totp(secret: bytes, now: float, digits: int = 6) -> str:
    """Código para un instante: el contador es el tiempo dividido entre 30."""
    return hotp(secret, int(now) // STEP, digits)


def verify(secret: bytes, code: str, now: float, window: int = 1) -> bool:
    """Acepta el intervalo actual y los vecinos, por si el reloj está desfasado."""
    current = int(now) // STEP
    return any(
        hmac.compare_digest(hotp(secret, current + drift), code)
        for drift in range(-window, window + 1)
    )


def check_rfc_vectors() -> None:
    """Compara con los valores publicados en los RFC 4226 y 6238."""
    secret = b"12345678901234567890"
    assert hotp(secret, 0) == "755224"
    assert hotp(secret, 1) == "287082"
    assert totp(secret, 59, digits=8) == "94287082"
    assert totp(secret, 1111111109, digits=8) == "07081804"
    print("Vectores de los RFC: correctos")


if __name__ == "__main__":
    check_rfc_vectors()
    demo_secret = "JBSWY3DPEHPK3PXP"  # secreto público de ejemplo: no lo uses en cuentas reales
    key = base64.b32decode(demo_secret)
    print("Código actual:", totp(key, time.time()))
    print("Vence en", STEP - int(time.time()) % STEP, "segundos")
