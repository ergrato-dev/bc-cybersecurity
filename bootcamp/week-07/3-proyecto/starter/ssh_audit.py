"""Audita la configuración efectiva de un servidor SSH. Completa los TODO."""

import subprocess
import sys
import tempfile
from pathlib import Path

# Opción -> valor seguro.
EXPECTED = {
    "passwordauthentication": "no",
    "kbdinteractiveauthentication": "no",
    "permitrootlogin": "no",
    "permitemptypasswords": "no",
    "x11forwarding": "no",
}
MAX_AUTH_TRIES = 4
ALGORITHM_OPTIONS = ("ciphers", "macs", "kexalgorithms")


def is_weak(algorithm: str) -> bool:
    """Lista: reconoce algoritmos retirados."""
    name = algorithm.split("@")[0]
    return "-cbc" in name or "md5" in name or "arcfour" in name or "sha1" in name


def parse(text: str) -> dict[str, list[str]]:
    """'allowusers ana' y 'allowusers luis' -> {"allowusers": ["ana", "luis"]}."""
    # TODO 5: separa cada línea en opción (minúsculas) y valor; acumula los repetidos.
    # Ignora las líneas vacías. Una opción puede venir sin valor.
    return {}


def audit(settings: dict[str, list[str]]) -> list[str]:
    """Un texto por hallazgo, que empieza por el nombre de la opción."""
    findings: list[str] = []
    # TODO 6: compara con EXPECTED. Si la opción no aparece, también es un hallazgo.
    # TODO 7: "maxauthtries" no debe superar MAX_AUTH_TRIES.
    # TODO 8: debe existir "allowusers" o "allowgroups".
    # TODO 9: en ALGORITHM_OPTIONS, un hallazgo por cada algoritmo con is_weak.
    # TODO 10: tu comprobación propia.
    return findings


def effective_config(path: Path) -> str:
    """Lista: pide a sshd la configuración efectiva, con una clave temporal."""
    with tempfile.TemporaryDirectory() as folder:
        key = f"{folder}/key"
        subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", key], check=True)
        command = ["/usr/sbin/sshd", "-T", "-f", str(path.resolve()), "-h", key]
        result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        sys.exit(f"sshd rechazó el archivo: {result.stderr.strip()}")
    return result.stdout


if __name__ == "__main__":
    found = audit(parse(effective_config(Path(sys.argv[1]))))
    print("\n".join(found) if found else "Sin hallazgos")
    sys.exit(bool(found))
