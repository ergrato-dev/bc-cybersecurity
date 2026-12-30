"""Mide cuánto tarda Argon2id con distintos parámetros en este equipo."""

import time

from argon2 import PasswordHasher

# (memoria en KiB, vueltas). La primera fila es demasiado débil a propósito.
SETTINGS = [(1024, 1), (19456, 2), (47104, 1), (65536, 3), (262144, 3)]

if __name__ == "__main__":
    print(f"{'Memoria':>10}{'Vueltas':>9}{'ms por hash':>13}{'por segundo':>13}")
    for memory, rounds in SETTINGS:
        hasher = PasswordHasher(memory_cost=memory, time_cost=rounds, parallelism=1)
        started = time.perf_counter()
        for _ in range(3):
            hasher.hash("clave de prueba")
        seconds = (time.perf_counter() - started) / 3
        print(f"{memory // 1024:>6} MiB{rounds:>9}{seconds * 1000:>13.1f}{1 / seconds:>13.0f}")
