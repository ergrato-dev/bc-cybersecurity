"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import json
import unittest
from base64 import b64encode
from datetime import datetime, timedelta, timezone

from cryptography import x509
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from signed_docs import (
    DocumentError,
    build_certificate,
    check_certificate,
    common_name,
    create_ca,
    issue,
    sign,
    sign_with_certificate,
    verify,
    verify_with_ca,
)

NOW = datetime(2026, 3, 2, tzinfo=timezone.utc)
DATA = b"Formula: 1 tableta cada 12 horas"


class TestFirma(unittest.TestCase):
    def setUp(self):
        self.key = Ed25519PrivateKey.generate()
        self.package = sign(DATA, "formula-81.txt", "formula", self.key)

    def test_ida_y_vuelta(self):
        restored = json.loads(json.dumps(self.package))
        self.assertEqual(verify(restored, self.key.public_key()), DATA)

    def test_detecta_cambios(self):
        changes = {
            "data": b64encode(b"Formula: 9 tabletas").decode(),
            "name": "formula-99.txt",
            "kind": "borrador",
        }
        for field, value in changes.items():
            with self.subTest(field), self.assertRaises(DocumentError):
                verify(self.package | {field: value}, self.key.public_key())

    def test_otra_persona(self):
        other = Ed25519PrivateKey.generate()
        with self.assertRaises(DocumentError):
            verify(self.package, other.public_key())


class TestAutoridad(unittest.TestCase):
    def setUp(self):
        self.ca_key, self.ca = create_ca("Clinica de practica", NOW)
        self.key = Ed25519PrivateKey.generate()
        self.cert = issue(self.ca_key, self.ca, "Dra. Prueba", self.key.public_key(), NOW)

    def package(self, key=None, cert=None):
        return sign_with_certificate(DATA, "f.txt", "formula", key or self.key, cert or self.cert)

    def test_emision(self):
        self.assertEqual(common_name(self.cert), "Dra. Prueba")
        limits = self.cert.extensions.get_extension_for_class(x509.BasicConstraints).value
        self.assertFalse(limits.ca)

    def test_documento_valido(self):
        self.assertEqual(verify_with_ca(self.package(), self.ca, NOW, set()), ("Dra. Prueba", DATA))

    def test_fechas(self):
        for moment in (NOW - timedelta(days=1), NOW + timedelta(days=91)):
            with self.subTest(moment), self.assertRaises(DocumentError):
                check_certificate(self.cert, self.ca, moment, set())
        check_certificate(self.cert, self.ca, NOW + timedelta(days=89), set())

    def test_revocado(self):
        with self.assertRaises(DocumentError):
            verify_with_ca(self.package(), self.ca, NOW, {self.cert.serial_number})

    def test_impostor_con_el_mismo_nombre(self):
        fake_key, fake_ca = create_ca("Clinica de practica", NOW)
        fake = issue(fake_key, fake_ca, "Dra. Prueba", self.key.public_key(), NOW)
        with self.assertRaises(DocumentError):
            verify_with_ca(self.package(cert=fake), self.ca, NOW, set())

    def test_firmante_no_puede_emitir(self):
        intruder = Ed25519PrivateKey.generate()
        cert = build_certificate("Intruso", intruder.public_key(), "Dra. Prueba", self.key, NOW, 30, False)
        with self.assertRaises(DocumentError):
            verify_with_ca(self.package(intruder, cert), self.ca, NOW, set())

    def test_certificado_ajeno(self):
        intruder = Ed25519PrivateKey.generate()
        with self.assertRaises(DocumentError):
            verify_with_ca(self.package(key=intruder), self.ca, NOW, set())


# Agrega aquí tu prueba (incremento 2).

if __name__ == "__main__":
    unittest.main()
