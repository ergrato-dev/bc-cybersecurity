"""Ordena hallazgos por plazo. Puntuaciones reales al 2026-12-29; los sistemas son inventados."""

import json
from pathlib import Path


def deadline(item: dict) -> int:
    """Días para corregir, según la regla de la teoría."""
    # Paso 2: KEV -> 2. Alta (cvss >= 7) y (expuesta o epss >= 0.10) -> 7.
    #         Alta o expuesta -> 30. Las demás -> 90.
    return 0


if __name__ == "__main__":
    items = json.loads((Path(__file__).parent / "hallazgos.json").read_text())
    for item in sorted(items, key=lambda item: (deadline(item), -item["epss"])):
        mark = "KEV" if item["kev"] else "   "
        print(f"{deadline(item):3} días  {item['cvss']:4}  {item['epss']:.4f}  {mark}  {item['cve']:15} {item['componente']:18} {item['donde']}")
