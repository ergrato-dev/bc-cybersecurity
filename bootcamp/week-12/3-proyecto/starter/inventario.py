"""Inventario de dependencias, fallas conocidas y plazos. Completa los TODO.

Uso: python inventario.py uv.lock
"""

import json
import sys
import tomllib
from datetime import UTC, date, datetime
from pathlib import Path

FOLDER = Path(__file__).parent
BLOCK_DAYS = 7  # Una falla con este plazo o menos detiene la publicación.


def read_lock(text: str) -> list[dict]:
    """[{"name": str, "version": str, "direct": bool}, …], sin el proyecto propio."""
    packages = tomllib.loads(text)["package"]
    # El proyecto propio tiene "virtual" o "editable" en source; los ajenos, "registry".
    # Sus "dependencies" son las directas: [{"name": "jinja2"}, …].
    # TODO 1
    return []


def sbom(packages: list[dict]) -> dict:
    """Documento CycloneDX 1.6."""
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "version": 1,
        "metadata": {"timestamp": datetime.now(UTC).isoformat(timespec="seconds")},
        # TODO 2: por paquete: type "library", name, version y purl "pkg:pypi/nombre@versión".
        "components": [],
    }


def parse_version(version: str) -> tuple[int, ...]:
    """'1.26.4' -> (1, 26, 4). Python compara tuplas número a número.

    Límite conocido: no entiende versiones como 2.0rc1; falla en lugar de adivinar.
    """
    return tuple(int(part) for part in version.split("."))


def is_affected(version: str, ranges: list[dict]) -> bool:
    """ranges: [{"introduced": "0", "fixed": "1.26.17"}, …]. fixed ya está corregida."""
    # TODO 3
    return False


def find(packages: list[dict], advisories: list[dict]) -> list[dict]:
    """Listo: une cada paquete con los avisos que lo afectan."""
    return [
        {**advisory, "version": package["version"], "direct": package["direct"]}
        for package in packages
        for advisory in advisories
        if advisory["package"] == package["name"] and is_affected(package["version"], advisory["ranges"])
    ]


def deadline(finding: dict, exposed: bool) -> int:
    """Días para corregir: 2, 7, 30 o 90."""
    # TODO 4: usa kev, cvss, epss y exposed según la tabla de la teoría 02.
    return 90


def is_excepted(finding: dict, exceptions: list[dict], today: date) -> bool:
    """Una excepción vale si coincide el id y hoy no pasa de su fecha "vence" (AAAA-MM-DD)."""
    # TODO 5
    return False


def main(lock: Path, exposed: bool = True, today: date | None = None) -> int:
    """Escribe sbom.json, muestra el plan y devuelve 0 (puede publicarse) o 1."""
    packages = read_lock(lock.read_text())
    (FOLDER / "sbom.json").write_text(json.dumps(sbom(packages), indent=2))
    advisories = json.loads((FOLDER / "avisos.json").read_text())
    exceptions = json.loads((FOLDER / "excepciones.json").read_text())
    findings = find(packages, advisories)
    for finding in sorted(findings, key=lambda item: deadline(item, exposed)):
        excepted = is_excepted(finding, exceptions, today or date.today())
        kind = "directa" if finding["direct"] else "transitiva"
        print(
            f"{deadline(finding, exposed):3} días  {finding['id']:15} {finding['package']} {finding['version']}"
            f" ({kind}), CVSS {finding['cvss']}{'  [excepción]' if excepted else ''}"
        )
    # TODO 6: 1 si alguna falla sin excepción tiene deadline <= BLOCK_DAYS.
    return 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
