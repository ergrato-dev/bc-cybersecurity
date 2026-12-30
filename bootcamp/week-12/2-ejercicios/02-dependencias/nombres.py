"""Avisa si un paquete se parece demasiado a uno conocido."""

import difflib
import sys

KNOWN = ["requests", "urllib3", "jinja2", "flask", "django", "numpy", "pandas", "cryptography", "pyyaml", "beautifulsoup4"]


def suspicious(name: str) -> str | None:
    """Devuelve el nombre conocido al que se parece, o None."""
    # Paso 5: si name está en KNOWN, no es sospechoso. Si no, usa
    # difflib.get_close_matches(name, KNOWN, n=1, cutoff=0.8).
    return None


if __name__ == "__main__":
    for name in sys.argv[1:]:
        print(f"{name}: {'se parece a ' + suspicious(name) if suspicious(name) else 'sin parecido'}")
