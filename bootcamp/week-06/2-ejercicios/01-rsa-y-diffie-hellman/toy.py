"""RSA y Diffie-Hellman con números pequeños, y los ataques que eso permite."""

import math
import secrets
import time


def make_rsa(p: int, q: int, e: int = 17) -> tuple[int, int, int]:
    """Devuelve n, e (públicos) y d (privado)."""
    phi = (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        raise ValueError("Elige otro e: comparte un factor con phi")
    return p * q, e, pow(e, -1, phi)


def factor(n: int) -> tuple[int, int]:
    """Busca un divisor impar por prueba directa."""
    for candidate in range(3, math.isqrt(n) + 1, 2):
        if n % candidate == 0:
            return candidate, n // candidate
    raise ValueError("Es primo")


def steal_private_key(n: int, e: int) -> int:
    """El atacante solo recibe la clave PÚBLICA."""
    p, q = factor(n)
    # Paso 3: calcula phi y devuelve d, igual que en make_rsa.
    return 0


def rsa_demo() -> None:
    n, e, d = make_rsa(61, 53)
    encrypted = pow(65, e, n)
    print(f"Pública: n={n}, e={e}   Privada: d={d}")
    print(f"65 cifrado: {encrypted}   descifrado: {pow(encrypted, d, n)}")
    print(f"65 cifrado otra vez: {pow(65, e, n)}")
    for p, q in ((61, 53), (10007, 10009), (1000003, 1000033), (15485863, 15485867)):
        n, e, d = make_rsa(p, q, 65537)
        started = time.perf_counter()
        stolen = steal_private_key(n, e)
        elapsed = (time.perf_counter() - started) * 1000
        print(f"n de {n.bit_length():>2} bits: {'clave robada' if stolen == d else 'sin robar'} en {elapsed:,.1f} ms")


P, G = 2_147_483_647, 7  # Públicos. Demasiado pequeños para uso real.


def diffie_hellman() -> None:
    a, b = secrets.randbelow(P - 2) + 1, secrets.randbelow(P - 2) + 1
    send_a, send_b = pow(G, a, P), pow(G, b, P)
    print(f"\nPor el canal viajan {send_a} y {send_b}")
    print("Ana y Luis obtienen lo mismo:", pow(send_b, a, P) == pow(send_a, b, P))


def man_in_the_middle() -> None:
    a, b, m = (secrets.randbelow(P - 2) + 1 for _ in range(3))
    fake = pow(G, m, P)  # Mallory envía este valor a los dos.
    ana, luis = pow(fake, a, P), pow(fake, b, P)
    # Paso 5: calcula lo que obtiene Mallory con cada uno, a partir de lo que
    # Ana y Luis envían: pow(G, a, P) y pow(G, b, P).
    mallory_ana, mallory_luis = 0, 0
    print("Ana y Luis comparten secreto:", ana == luis)
    print("Mallory comparte uno con cada uno:", (mallory_ana, mallory_luis) == (ana, luis))


if __name__ == "__main__":
    rsa_demo()
    diffie_hellman()
    man_in_the_middle()
