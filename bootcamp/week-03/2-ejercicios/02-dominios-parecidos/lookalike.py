"""Detecta dominios que imitan a otros. Heurística para aprender, no un producto."""

import unicodedata

TRUSTED = ("banco-andino.example", "mercadito.example", "papeleria-norte.example")
TWO_PART_SUFFIXES = {"com.co", "edu.co", "gov.co", "org.co"}

# Letras de otros alfabetos y cifras que se confunden con letras latinas.
CONFUSABLES = str.maketrans(
    {"а": "a", "е": "e", "о": "o", "р": "p", "с": "c", "і": "i", "0": "o", "1": "l", "3": "e", "5": "s"}
)


def owner(host: str) -> str:
    """Parte registrada del dominio, leyendo de derecha a izquierda."""
    parts = host.lower().rstrip(".").split(".")
    # Límite: lista corta de sufijos; un sistema real usa la Public Suffix List completa.
    size = 3 if ".".join(parts[-2:]) in TWO_PART_SUFFIXES else 2
    return ".".join(parts[-size:])


def skeleton(domain: str) -> str:
    """Forma simplificada: dos dominios que se ven igual comparten esqueleto."""
    text = unicodedata.normalize("NFKC", domain.lower()).translate(CONFUSABLES)
    # Paso 3: "rn" se ve como "m". Agrega ese reemplazo.
    return text


def distance(a: str, b: str) -> int:
    """Distancia de Levenshtein: cambios mínimos para convertir a en b."""
    previous = list(range(len(b) + 1))
    for i, char_a in enumerate(a, 1):
        current = [i]
        for j, char_b in enumerate(b, 1):
            current.append(
                min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (char_a != char_b))
            )
        previous = current
    return previous[-1]


def assess(host: str) -> str:
    domain = owner(host)
    if domain in TRUSTED:
        return "conocido"
    for trusted in TRUSTED:
        brand = trusted.split(".")[0]
        if skeleton(domain) == skeleton(trusted):
            return f"IMITA a {trusted}: caracteres que se confunden"
        if brand in host.lower():
            return f"IMITA a {trusted}: usa la marca en otro dominio"
        if distance(domain, trusted) <= 2:
            return f"IMITA a {trusted}: muy parecido"
    return "desconocido: no hay evidencia"


if __name__ == "__main__":
    hosts = [
        "www.banco-andino.example",
        "banc0-andino.example",
        "bаnco-andino.example",  # la primera «a» es cirílica
        "rnercadito.example",
        "banco-andino.example.portal-pagos.example",
        "banco-andino-soporte.example",
        "papelera-norte.example",
        "biblioteca.example",
    ]
    for host in hosts:
        print(f"{host:<45}{assess(host)}")
