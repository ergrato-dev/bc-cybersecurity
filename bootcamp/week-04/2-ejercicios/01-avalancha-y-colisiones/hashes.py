"""Efecto avalancha y búsqueda de colisiones en un hash recortado."""

import hashlib
import sys


def changed_bits(a: str, b: str) -> int:
    """Cuenta los bits distintos entre los SHA-256 de dos textos."""
    first = int(hashlib.sha256(a.encode()).hexdigest(), 16)
    second = int(hashlib.sha256(b.encode()).hexdigest(), 16)
    return (first ^ second).bit_count()


def short_hash(text: str, bits: int) -> int:
    """Primeros bits de SHA-256: un hash débil a propósito."""
    return int.from_bytes(hashlib.sha256(text.encode()).digest()) >> (256 - bits)


def find_collision(bits: int) -> tuple[str, str, int]:
    """Guarda cada hash visto hasta que uno se repite."""
    seen: dict[int, str] = {}
    attempt = 0
    while True:
        text = f"documento-{attempt}"
        value = short_hash(text, bits)
        # Paso 4: si value ya está en seen, devuelve (seen[value], text, attempt + 1).
        seen[value] = text
        attempt += 1
        if attempt > 5_000_000:
            raise SystemExit("Sin colisión: completa el paso 4.")


if __name__ == "__main__":
    print("Bits que cambian de 256:")
    for a, b in (("hola", "Hola"), ("hola", "hola "), ("hola", "hola")):
        print(f"  {a!r} y {b!r}: {changed_bits(a, b)}")

    for bits in [int(value) for value in sys.argv[1:]]:
        first, second, attempts = find_collision(bits)
        print(f"{bits} bits: {first} y {second} chocan tras {attempts:,} intentos")
        assert first != second and short_hash(first, bits) == short_hash(second, bits)
