"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import contextlib
import io
import json
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

import inventario
from inventario import deadline, find, is_affected, is_excepted, main, read_lock, sbom

FOLDER = Path(__file__).parent
LOCK = (FOLDER / "uv.lock").read_text()
ADVISORIES = json.loads((FOLDER / "avisos.json").read_text())


class TestInventario(unittest.TestCase):
    def test_paquetes(self):
        names = {package["name"] for package in read_lock(LOCK)}
        self.assertEqual(
            names, {"certifi", "charset-normalizer", "idna", "jinja2", "markupsafe", "requests", "urllib3"}
        )

    def test_directas(self):
        direct = {package["name"] for package in read_lock(LOCK) if package["direct"]}
        self.assertEqual(direct, {"jinja2", "requests", "urllib3"})

    def test_sbom(self):
        document = sbom([{"name": "requests", "version": "2.31.0", "direct": True}])
        self.assertEqual((document["bomFormat"], document["specVersion"]), ("CycloneDX", "1.6"))
        component = document["components"][0]
        self.assertEqual(component["type"], "library")
        self.assertEqual(component["purl"], "pkg:pypi/requests@2.31.0")
        self.assertEqual((component["name"], component["version"]), ("requests", "2.31.0"))


class TestVersiones(unittest.TestCase):
    RANGES = [{"introduced": "2.0.0", "fixed": "2.0.6"}, {"introduced": "0", "fixed": "1.26.17"}]

    def test_dentro_y_fuera(self):
        expected = {"1.26.4": True, "1.26.16": True, "1.26.17": False, "1.26.18": False, "2.0.0": True, "2.0.6": False}
        for version, affected in expected.items():
            with self.subTest(version):
                self.assertIs(is_affected(version, self.RANGES), affected)

    def test_antes_de_introducida(self):
        self.assertFalse(is_affected("1.25.3", [{"introduced": "1.25.4", "fixed": "1.26.5"}]))

    def test_hallazgos_del_ejemplo(self):
        found = {finding["id"] for finding in find(read_lock(LOCK), ADVISORIES)}
        self.assertEqual(found, {"CVE-2024-56326", "CVE-2024-47081", "CVE-2021-33503", "CVE-2023-43804"})


class TestDecision(unittest.TestCase):
    def test_plazos(self):
        cases = [
            ({"kev": True, "cvss": 5.0, "epss": 0.0}, False, 2),
            ({"kev": False, "cvss": 7.0, "epss": 0.0}, True, 7),
            ({"kev": False, "cvss": 9.8, "epss": 0.10}, False, 7),
            ({"kev": False, "cvss": 9.8, "epss": 0.09}, False, 30),
            ({"kev": False, "cvss": 6.9, "epss": 0.5}, True, 30),
            ({"kev": False, "cvss": 6.9, "epss": 0.5}, False, 90),
        ]
        for finding, exposed, days in cases:
            with self.subTest(finding=finding, exposed=exposed):
                self.assertEqual(deadline(finding, exposed), days)

    def test_excepciones(self):
        exceptions = [{"id": "CVE-1", "vence": "2026-06-30"}]
        self.assertTrue(is_excepted({"id": "CVE-1"}, exceptions, date(2026, 6, 30)))
        self.assertFalse(is_excepted({"id": "CVE-1"}, exceptions, date(2026, 7, 1)))
        self.assertFalse(is_excepted({"id": "CVE-2"}, exceptions, date(2026, 1, 1)))

    def run_main(self, exposed: bool, today: date) -> int:
        with contextlib.redirect_stdout(io.StringIO()):
            return main(FOLDER / "uv.lock", exposed, today)

    def test_codigo_de_salida(self):
        self.assertEqual(self.run_main(True, date(2026, 6, 1)), 0)  # Ambas excepciones vigentes.
        self.assertEqual(self.run_main(True, date(2026, 12, 1)), 1)  # Una ya venció.
        self.assertEqual(self.run_main(False, date(2026, 12, 1)), 0)  # Sin exposición, 30 días.

    def test_escribe_el_sbom(self):
        self.run_main(True, date(2026, 6, 1))
        self.assertEqual(len(json.loads((FOLDER / "sbom.json").read_text())["components"]), 7)

    def test_kev_siempre_detiene(self):
        with patch.object(inventario, "find", return_value=[
            {"id": "CVE-9", "package": "x", "version": "1", "direct": False, "kev": True, "cvss": 5.0, "epss": 0.0}
        ]):
            self.assertEqual(self.run_main(False, date(2026, 6, 1)), 1)


# Agrega aquí tu prueba (incremento 2).

if __name__ == "__main__":
    unittest.main()
