"""Calcula la entropía de una clave aleatoria y el tiempo para recorrerlas todas."""

import math

ONLINE = 100  # intentos por segundo contra un formulario sin límite
OFFLINE = 10_000_000_000  # intentos por segundo contra un hash rápido robado


def entropy_bits(length: int, alphabet_size: int) -> float:
    """Bits de entropía. Solo es válido si cada símbolo se eligió al azar."""
    return length * math.log2(alphabet_size)


def seconds_to_exhaust(bits: float, guesses_per_second: int) -> float:
    return 2**bits / guesses_per_second


def human(seconds: float) -> str:
    """Convierte segundos en una unidad fácil de leer."""
    for name, size in (("años", 31_557_600), ("días", 86_400), ("horas", 3_600), ("min", 60)):
        if seconds >= size:
            return f"{seconds / size:,.1f} {name}"
    return f"{seconds:.3f} s"


if __name__ == "__main__":
    cases = [
        ("8 caracteres de todo tipo", 8, 94),
        ("15 letras minúsculas", 15, 26),
        ("5 palabras al azar", 5, 7776),
        ("6 palabras al azar", 6, 7776),
        # Paso 2: agrega aquí un PIN de 4 dígitos
    ]
    print(f"{'Clave':<28}{'Bits':>6}  {'En línea':>28}  {'Sin conexión':>28}")
    for name, length, alphabet in cases:
        bits = entropy_bits(length, alphabet)
        online = human(seconds_to_exhaust(bits, ONLINE))
        offline = human(seconds_to_exhaust(bits, OFFLINE))
        print(f"{name:<28}{bits:>6.1f}  {online:>28}  {offline:>28}")
