"""Manifiesto de integridad con HMAC. Completa los TODO; no cambies las firmas."""

import hashlib
import hmac
import json
import secrets
import sys
from pathlib import Path


def file_hashes(folder: Path) -> dict[str, str]:
    """SHA-256 de cada archivo, con su ruta relativa. Lee por bloques."""
    result = {}
    for path in sorted(folder.rglob("*")):
        if path.is_file():
            with path.open("rb") as handle:
                digest = hashlib.file_digest(handle, "sha256").hexdigest()
            result[path.relative_to(folder).as_posix()] = digest
    return result


def compute_tag(files: dict[str, str], key: bytes) -> str:
    """HMAC de la lista. sort_keys asegura los mismos bytes en ambos lados."""
    message = json.dumps(files, sort_keys=True).encode()
    return hmac.new(key, message, hashlib.sha256).hexdigest()


def build(folder: Path, key: bytes) -> dict:
    # TODO 6: devuelve {"files": hashes de la carpeta, "tag": su HMAC}.
    return {"files": {}, "tag": ""}


def check(folder: Path, manifest: dict, key: bytes) -> dict[str, list[str]]:
    """Devuelve {"modified": [...], "added": [...], "removed": [...]}."""
    # TODO 7: compara el HMAC en tiempo constante; ValueError si no coincide.
    # TODO 8: compara la lista guardada con el estado actual de la carpeta.
    return {"modified": [], "added": [], "removed": []}


if __name__ == "__main__":
    # Uso: python manifest.py crear|revisar CARPETA MANIFIESTO CLAVE
    # El manifiesto y la clave deben quedar FUERA de la carpeta vigilada.
    action, folder, manifest_path, key_path = sys.argv[1], *map(Path, sys.argv[2:5])
    if action == "crear":
        if not key_path.exists():
            key_path.write_bytes(secrets.token_bytes(32))
            key_path.chmod(0o600)
        manifest_path.write_text(json.dumps(build(folder, key_path.read_bytes()), indent=2))
        print("Manifiesto creado")
    else:
        print(check(folder, json.loads(manifest_path.read_text()), key_path.read_bytes()))
