"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import copy
import json
import unittest
from base64 import b64decode, b64encode

from vault import VaultError, add_slot, derive_kek, remove_slot, seal, unseal

# Parámetros mínimos para que las pruebas sean rápidas. No los uses en producción.
FAST = {"time_cost": 1, "memory_cost": 64, "parallelism": 1}
DATA = b"paciente,diagnostico\nLuna,otitis\n"
MAIN, OTHER = "canta lento perro azul", "nube mesa tren verde"


def flip(text: str) -> str:
    raw = bytearray(b64decode(text))
    raw[0] ^= 1
    return b64encode(raw).decode()


class TestCifrado(unittest.TestCase):
    def setUp(self):
        self.box = seal(DATA, "datos.csv", MAIN, FAST)

    def test_derivacion(self):
        key = derive_kek(MAIN, b"s" * 16, FAST)
        self.assertEqual(len(key), 32)
        self.assertEqual(key, derive_kek(MAIN, b"s" * 16, FAST))
        self.assertNotEqual(key, derive_kek(MAIN, b"t" * 16, FAST))

    def test_ida_y_vuelta(self):
        restored = json.loads(json.dumps(self.box))
        self.assertEqual(unseal(restored, MAIN), DATA)

    def test_no_queda_texto_claro(self):
        self.assertNotIn(b"Luna", b64decode(self.box["data"]))
        self.assertNotIn(MAIN, json.dumps(self.box))

    def test_nada_se_repite(self):
        again = seal(DATA, "datos.csv", MAIN, FAST)
        for field in ("nonce", "data"):
            self.assertNotEqual(self.box[field], again[field])
        for field in ("salt", "nonce", "key"):
            self.assertNotEqual(self.box["slots"][0][field], again["slots"][0][field])

    def test_clave_incorrecta(self):
        with self.assertRaises(VaultError):
            unseal(self.box, OTHER)

    def test_detecta_alteraciones(self):
        for field in ("data", "nonce"):
            altered = copy.deepcopy(self.box)
            altered[field] = flip(altered[field])
            with self.subTest(field), self.assertRaises(VaultError):
                unseal(altered, MAIN)
        for path, value in (("name", "otro.csv"), ("label", "otra")):
            altered = copy.deepcopy(self.box)
            (altered if path == "name" else altered["slots"][0])[path] = value
            with self.subTest(path), self.assertRaises(VaultError):
                unseal(altered, MAIN)


class TestRanuras(unittest.TestCase):
    def setUp(self):
        self.box = seal(DATA, "datos.csv", MAIN, FAST)
        self.data = self.box["data"]

    def test_dos_puertas(self):
        add_slot(self.box, MAIN, "recuperacion", OTHER, FAST)
        self.assertEqual(unseal(self.box, MAIN), DATA)
        self.assertEqual(unseal(self.box, OTHER), DATA)

    def test_cambiar_clave_no_toca_los_datos(self):
        add_slot(self.box, MAIN, "nueva", OTHER, FAST)
        remove_slot(self.box, OTHER, "principal")
        self.assertEqual(self.box["data"], self.data)
        self.assertEqual(unseal(self.box, OTHER), DATA)
        with self.assertRaises(VaultError):
            unseal(self.box, MAIN)

    def test_exige_clave_valida(self):
        with self.assertRaises(VaultError):
            add_slot(self.box, OTHER, "intruso", OTHER, FAST)
        add_slot(self.box, MAIN, "recuperacion", OTHER, FAST)
        with self.assertRaises(VaultError):
            remove_slot(self.box, "ninguna", "principal")
        self.assertEqual(len(self.box["slots"]), 2)

    def test_etiquetas(self):
        with self.assertRaises(VaultError):
            add_slot(self.box, MAIN, "principal", OTHER, FAST)
        with self.assertRaises(VaultError):
            remove_slot(self.box, MAIN, "principal")
        add_slot(self.box, MAIN, "recuperacion", OTHER, FAST)
        with self.assertRaises(VaultError):
            remove_slot(self.box, MAIN, "no existe")


# Agrega aquí tu prueba (incremento 2).

if __name__ == "__main__":
    unittest.main()
