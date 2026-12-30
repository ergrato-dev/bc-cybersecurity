"""Pruebas del auditor. Ejecuta: python -m unittest -v"""

import unittest

from ssh_audit import audit, parse

SAFE = """passwordauthentication no
kbdinteractiveauthentication no
permitrootlogin no
permitemptypasswords no
x11forwarding no
maxauthtries 3
allowusers ana
allowusers luis
ciphers aes256-gcm@openssh.com,chacha20-poly1305@openssh.com
macs hmac-sha2-256-etm@openssh.com
kexalgorithms mlkem768x25519-sha256,curve25519-sha256
"""


def options(text: str) -> list[str]:
    return [finding.split()[0].strip(":") for finding in audit(parse(text))]


class TestAuditor(unittest.TestCase):
    def test_parse(self):
        settings = parse("AllowUsers ana\nallowusers luis\n\nbanner none\nchrootdirectory\n")
        self.assertEqual(settings["allowusers"], ["ana", "luis"])
        self.assertEqual(settings["banner"], ["none"])
        self.assertIn("chrootdirectory", settings)

    def test_seguro(self):
        self.assertEqual(options(SAFE), [])

    def test_cada_opcion(self):
        for option in ("passwordauthentication", "permitrootlogin", "x11forwarding"):
            with self.subTest(option):
                self.assertEqual(options(SAFE.replace(f"{option} no", f"{option} yes")), [option])

    def test_valor_enganoso(self):
        text = SAFE.replace("permitrootlogin no", "permitrootlogin without-password")
        self.assertEqual(options(text), ["permitrootlogin"])

    def test_opcion_ausente(self):
        self.assertEqual(options(SAFE.replace("permitrootlogin no\n", "")), ["permitrootlogin"])

    def test_intentos(self):
        self.assertEqual(options(SAFE.replace("maxauthtries 3", "maxauthtries 10")), ["maxauthtries"])

    def test_usuarios(self):
        text = SAFE.replace("allowusers ana\nallowusers luis\n", "")
        self.assertEqual(len(options(text)), 1)
        self.assertEqual(options(text + "allowgroups admin\n"), [])

    def test_algoritmos_debiles(self):
        text = SAFE.replace("ciphers ", "ciphers aes128-cbc,3des-cbc,").replace("macs ", "macs hmac-sha1,")
        self.assertEqual(sorted(options(text)), ["ciphers", "ciphers", "macs"])


# Agrega aquí tu prueba (incremento 2).

if __name__ == "__main__":
    unittest.main()
