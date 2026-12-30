"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import tempfile
import unittest
from pathlib import Path

from argon2 import PasswordHasher

from credential_store import CredentialStore, legacy_hash
from manifest import build, check

# Parámetros mínimos para que las pruebas sean rápidas. No los uses en producción.
FAST = PasswordHasher(memory_cost=64, time_cost=1, parallelism=1)
GOOD = "canta lento perro azul"


class TestStore(unittest.TestCase):
    def setUp(self):
        self.store = CredentialStore({"eva": {"scheme": "sha256", "hash": legacy_hash(GOOD)}}, FAST)

    def test_registro_y_verificacion(self):
        self.store.register("ana", GOOD)
        self.assertEqual(self.store.users["ana"]["scheme"], "argon2")
        self.assertTrue(self.store.verify("ana", GOOD))
        self.assertFalse(self.store.verify("ana", "otra"))
        self.assertFalse(self.store.verify("nadie", GOOD))

    def test_misma_clave_distinto_hash(self):
        self.store.register("ana", GOOD)
        self.store.register("luis", GOOD)
        self.assertNotEqual(self.store.users["ana"]["hash"], self.store.users["luis"]["hash"])

    def test_no_sobrescribe(self):
        self.store.register("ana", GOOD)
        with self.assertRaises(ValueError):
            self.store.register("ana", "otra")

    def test_rechaza_heredado_sin_envolver(self):
        self.assertFalse(self.store.verify("eva", GOOD))

    def test_envolver(self):
        self.assertEqual(self.store.wrap_legacy(), 1)
        self.assertEqual(self.store.wrap_legacy(), 0)
        self.assertEqual(self.store.users["eva"]["scheme"], "argon2-sha256")
        self.assertNotIn(legacy_hash(GOOD), str(self.store.users))

    def test_migra_solo_si_acierta(self):
        self.store.wrap_legacy()
        self.assertFalse(self.store.verify("eva", "otra"))
        self.assertEqual(self.store.users["eva"]["scheme"], "argon2-sha256")
        self.assertTrue(self.store.verify("eva", GOOD))
        self.assertEqual(self.store.users["eva"]["scheme"], "argon2")
        self.assertTrue(self.store.verify("eva", GOOD))

    def test_hash_robado_no_sirve_como_clave(self):
        self.store.wrap_legacy()
        self.assertFalse(self.store.verify("eva", legacy_hash(GOOD)))

    def test_sube_parametros(self):
        self.store.register("ana", GOOD)
        self.store.hasher = PasswordHasher(memory_cost=128, time_cost=1, parallelism=1)
        self.assertTrue(self.store.verify("ana", GOOD))
        self.assertIn("m=128", self.store.users["ana"]["hash"])


class TestManifest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)
        (self.folder / "sub").mkdir()
        (self.folder / "a.txt").write_text("uno")
        (self.folder / "sub" / "b.txt").write_text("dos")
        self.key = b"k" * 32
        self.manifest = build(self.folder, self.key)

    def test_sin_cambios(self):
        self.assertEqual(set(self.manifest["files"]), {"a.txt", "sub/b.txt"})
        self.assertEqual(
            check(self.folder, self.manifest, self.key), {"modified": [], "added": [], "removed": []}
        )

    def test_detecta_cambios(self):
        (self.folder / "a.txt").write_text("alterado")
        (self.folder / "sub" / "b.txt").unlink()
        (self.folder / "nuevo.txt").write_text("x")
        self.assertEqual(
            check(self.folder, self.manifest, self.key),
            {"modified": ["a.txt"], "added": ["nuevo.txt"], "removed": ["sub/b.txt"]},
        )

    def test_manifiesto_falsificado(self):
        (self.folder / "a.txt").write_text("alterado")
        forged = build(self.folder, b"x" * 32)
        with self.assertRaises(ValueError):
            check(self.folder, forged, self.key)


# Agrega aquí tu prueba (incremento 2).

if __name__ == "__main__":
    unittest.main()
