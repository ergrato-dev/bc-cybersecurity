"""Simula un saludo de WPA2 y muestra por qué se puede atacar sin conexión.

Todo ocurre en memoria: no usa la tarjeta Wi-Fi ni captura tráfico.
"""

import hashlib
import hmac
import os
import sys
import time


def make_pmk(password: str, ssid: str) -> bytes:
    """Clave maestra: la contraseña con el nombre de la red como sal."""
    return hashlib.pbkdf2_hmac("sha1", password.encode(), ssid.encode(), 4096, 32)


def make_mic(pmk: bytes, macs: list[bytes], nonces: list[bytes], frame: bytes) -> bytes:
    """Código que demuestra conocer la clave (primeros 16 bytes de la PTK)."""
    data = b"".join(sorted(macs) + sorted(nonces))
    kck = hmac.new(pmk, b"Pairwise key expansion\0" + data + b"\0", hashlib.sha1).digest()[:16]
    return hmac.new(kck, frame, hashlib.sha1).digest()[:16]


def handshake(password: str, ssid: str) -> dict:
    """Lo que viaja por el aire. La contraseña no aparece."""
    visible = {
        "ssid": ssid,
        "macs": [os.urandom(6), os.urandom(6)],
        "nonces": [os.urandom(32), os.urandom(32)],
        "frame": b"mensaje 2 de 4",
    }
    pmk = make_pmk(password, ssid)
    visible["mic"] = make_mic(pmk, visible["macs"], visible["nonces"], visible["frame"])
    return visible


def attack(captured: dict, words: list[str]) -> str | None:
    """Prueba candidatas usando solo lo capturado."""
    for word in words:
        # Paso 3: calcula la PMK de word, luego su MIC, y si coincide con
        # captured["mic"] devuelve word.
        pass
    return None


if __name__ == "__main__":
    vector = make_pmk("password", "IEEE").hex()
    assert vector.startswith("f42c6fc52df0ebef9ebb4b90b38a5f90"), "PMK incorrecta"

    ssid = "CASA-81"
    password = sys.argv[1] if len(sys.argv) > 1 else "futbol2026"
    words = [f"{word}{suffix}" for word in ("colombia", "futbol", "familia", "mascota") for suffix in range(1950, 2030)]

    captured = handshake(password, ssid)
    print("Visible en el aire:", ", ".join(captured))
    started = time.perf_counter()
    print("Resultado:", attack(captured, words))
    seconds = time.perf_counter() - started
    print(f"{len(words)} candidatas como máximo, {seconds:.2f} s")
    print("Misma clave, otra red:", make_pmk(password, ssid)[:6].hex(), make_pmk(password, "OTRA")[:6].hex())
