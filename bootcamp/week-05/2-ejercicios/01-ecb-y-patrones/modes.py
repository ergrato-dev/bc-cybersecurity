"""Cifra una imagen con ECB y con CTR para comparar qué patrones quedan."""

import os
import struct
import zlib
from collections import Counter

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

WIDTH, HEIGHT = 256, 160


def draw() -> bytes:
    """Un candado blanco sobre fondo azul, en RGBA: 4 bytes por punto, 4 puntos por bloque."""
    pixels = bytearray()
    for y in range(HEIGHT):
        for x in range(WIDTH):
            body = 80 <= x < 176 and 72 <= y < 136
            ring = 24**2 <= (x - 128) ** 2 + (y - 72) ** 2 <= 36**2 and y < 72
            pixels += b"\xff\xff\xff\xff" if body or ring else b"\x16\x24\x3d\xff"
    return bytes(pixels)


def save_png(name: str, pixels: bytes) -> None:
    """Guarda los puntos como PNG, sin transparencia para que siempre se vean."""

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    rows = bytearray()
    for y in range(HEIGHT):
        rows.append(0)
        row = pixels[y * WIDTH * 4 : (y + 1) * WIDTH * 4]
        for x in range(0, len(row), 4):
            rows += row[x : x + 3]
    header = struct.pack(">IIBBBBB", WIDTH, HEIGHT, 8, 2, 0, 0, 0)
    with open(name, "wb") as handle:
        handle.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header))
        handle.write(chunk(b"IDAT", zlib.compress(bytes(rows))) + chunk(b"IEND", b""))


def encrypt(data: bytes, key: bytes, mode) -> bytes:
    encryptor = Cipher(algorithms.AES(key), mode).encryptor()
    return encryptor.update(data) + encryptor.finalize()


def repeated_blocks(data: bytes) -> int:
    """Cuántos bloques de 16 bytes aparecen más de una vez."""
    blocks = Counter(data[i : i + 16] for i in range(0, len(data), 16))
    # Paso 3: suma las apariciones de los bloques que se repiten.
    return 0


if __name__ == "__main__":
    key = os.urandom(32)
    image = draw()
    results = {
        "original": image,
        "ecb": encrypt(image, key, modes.ECB()),
        "ctr": encrypt(image, key, modes.CTR(os.urandom(16))),
    }
    total = len(image) // 16
    for name, data in results.items():
        save_png(f"{name}.png", data)
        print(f"{name:<9} bloques repetidos: {repeated_blocks(data):>6} de {total}")
