"""Comprueba una bandera. Uso: python verificar.py 1 'FLAG{…}'"""

import hashlib
import json
import sys
from pathlib import Path


def check(number: str, flag: str) -> bool:
    hashes = json.loads((Path(__file__).parent / "marcador.json").read_text())
    return hashlib.sha256(f"bc-cybersecurity-{number}-{flag.strip()}".encode()).hexdigest() == hashes[number]


if __name__ == "__main__":
    print("¡Correcta!" if check(sys.argv[1], sys.argv[2]) else "Todavía no")
