"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import unittest

from laboratorio import Lab
from migracion import classify, plan
from tls_audit import evaluate, inspect

HSTS = "Strict-Transport-Security: max-age=31536000; includeSubDomains\r\n"
GOOD = {"trusted": True, "error": None, "version": "TLSv1.3", "days_left": 60, "hsts": 31_536_000}


def topics(report: dict) -> list[str]:
    return [finding.split(":")[0] for finding in evaluate(report)]


class TestAuditor(unittest.TestCase):
    def setUp(self):
        self.lab = Lab()
        self.addCleanup(self.lab.close)

    def audit(self, host="sitio.example", ca=True, **options) -> dict:
        port = self.lab.serve(**options)
        return inspect(host, port, self.lab.ca_file if ca else None, "127.0.0.1")

    def test_sitio_correcto(self):
        self.assertEqual(self.audit(headers=HSTS), GOOD)

    def test_no_confiables(self):
        cases = {
            "vencido": {"days": -1},
            "otro nombre": {"name": "otro.example"},
            "CA desconocida": {"ca": False},
        }
        for label, options in cases.items():
            with self.subTest(label):
                report = self.audit(**options)
                self.assertFalse(report["trusted"])
                self.assertTrue(report["error"])
        self.lab.close()
        self.assertFalse(any(self.lab.requests), "Se envió una petición a un sitio no confiable")

    def test_sin_hsts(self):
        self.assertIsNone(self.audit()["hsts"])

    def test_evaluar(self):
        self.assertEqual(topics(GOOD), [])
        self.assertEqual(topics(GOOD | {"days_left": 14}), ["vencimiento"])
        self.assertEqual(topics(GOOD | {"days_left": 15}), [])
        self.assertEqual(topics(GOOD | {"version": "TLSv1.1"}), ["version"])
        self.assertEqual(topics(GOOD | {"hsts": None}), ["hsts"])
        self.assertEqual(topics(GOOD | {"hsts": 300}), ["hsts"])
        broken = {"trusted": False, "error": "vencido", "version": None, "days_left": None, "hsts": None}
        self.assertEqual(evaluate(broken), ["certificado: vencido"])


def item(algorithm, use, useful, migrate, name="x") -> dict:
    return {"nombre": name, "algoritmo": algorithm, "uso": use, "anios_util": useful, "anios_migrar": migrate}


class TestMigracion(unittest.TestCase):
    def test_vigentes(self):
        for algorithm in ("AES-256-GCM", "X25519MLKEM768", "ML-DSA-65", "SHA-256"):
            with self.subTest(algorithm):
                self.assertEqual(classify(item(algorithm, "confidencialidad", 60, 5), 12), "vigente")

    def test_confidencialidad(self):
        self.assertEqual(classify(item("X25519", "confidencialidad", 9, 4), 12), "urgente")
        self.assertEqual(classify(item("RSA-3072", "confidencialidad", 8, 4), 12), "planificar")

    def test_firma(self):
        self.assertEqual(classify(item("Ed25519", "firma", 9, 4), 12), "planificar")
        self.assertEqual(classify(item("Ed25519", "firma", 13, 1), 12), "urgente")
        self.assertEqual(classify(item("RSA-2048", "firma", 1, 15), 12), "urgente")

    def test_orden(self):
        items = [
            item("AES-256", "confidencialidad", 60, 1, "disco"),
            item("X25519", "confidencialidad", 0, 1, "web"),
            item("X25519", "confidencialidad", 60, 1, "historias"),
        ]
        self.assertEqual([name for _, name in plan(items, 12)], ["historias", "web", "disco"])


# Agrega aquí tu prueba (incremento 2).

if __name__ == "__main__":
    unittest.main()
