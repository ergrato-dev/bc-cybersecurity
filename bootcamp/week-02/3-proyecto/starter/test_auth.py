"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import unittest

from auth_service import (
    GENERIC_ERROR,
    AuthService,
    Throttle,
    TotpVerifier,
    hotp,
    load_blocklist,
    password_problems,
)

SECRET = b"12345678901234567890"
GOOD = "canta lento perro azul"


class TestPassword(unittest.TestCase):
    def problems(self, password, mfa=False):
        return password_problems(password, "mgomez", {"contraseña123456"}, mfa)

    def test_acepta_frase_larga_sin_simbolos(self):
        self.assertEqual(self.problems(GOOD), [])

    def test_minimo_15_sin_mfa(self):
        self.assertIn("corta", self.problems("a" * 14))
        self.assertNotIn("corta", self.problems("a" * 15))

    def test_minimo_8_con_mfa(self):
        self.assertIn("corta", self.problems("zxkvqwp", mfa=True))
        self.assertEqual(self.problems("zxkvqwpt", mfa=True), [])

    def test_rechaza_comun_sin_importar_mayusculas(self):
        self.assertIn("común", self.problems("Contraseña123456"))

    def test_rechaza_nombre_de_usuario(self):
        self.assertIn("contiene usuario", self.problems("hola soy MGomez siempre"))

    def test_lista_adaptada_al_dominio(self):
        self.assertGreaterEqual(len(load_blocklist()), 18, "Agrega al menos 10 claves de tu dominio")


class TestThrottle(unittest.TestCase):
    def test_tres_fallos_sin_espera(self):
        throttle = Throttle()
        for _ in range(3):
            throttle.failure("ana", 0)
        self.assertEqual(throttle.wait_seconds("ana", 0), 0)

    def test_espera_se_duplica(self):
        throttle, waits = Throttle(), []
        for attempt in range(1, 7):
            throttle.failure("ana", 0)
            if attempt > 3:
                waits.append(throttle.wait_seconds("ana", 0))
        self.assertEqual(waits, [2, 4, 8])

    def test_espera_maxima(self):
        throttle = Throttle()
        for _ in range(40):
            throttle.failure("ana", 0)
        self.assertEqual(throttle.wait_seconds("ana", 0), 300)

    def test_exito_reinicia_y_cuentas_independientes(self):
        throttle = Throttle()
        for _ in range(5):
            throttle.failure("ana", 0)
        self.assertEqual(throttle.wait_seconds("luis", 0), 0)
        throttle.success("ana")
        self.assertEqual(throttle.wait_seconds("ana", 0), 0)
        throttle.failure("ana", 0)
        self.assertEqual(throttle.wait_seconds("ana", 0), 0)


class TestTotp(unittest.TestCase):
    def test_acepta_vecinos_y_rechaza_lejanos(self):
        code = hotp(SECRET, 33)
        self.assertTrue(TotpVerifier(SECRET).verify(code, 33 * 30))
        self.assertTrue(TotpVerifier(SECRET).verify(code, 34 * 30))
        self.assertTrue(TotpVerifier(SECRET).verify(code, 32 * 30))
        self.assertFalse(TotpVerifier(SECRET).verify(code, 35 * 30))

    def test_un_solo_uso(self):
        verifier, code = TotpVerifier(SECRET), hotp(SECRET, 33)
        self.assertTrue(verifier.verify(code, 990))
        self.assertFalse(verifier.verify(code, 995))


class TestLogin(unittest.TestCase):
    def setUp(self):
        self.auth = AuthService()
        self.auth.register("ana", GOOD, SECRET)

    def test_correcto(self):
        self.assertEqual(self.auth.login("ana", GOOD, hotp(SECRET, 33), 990), "OK")

    def test_mismo_mensaje_en_todos_los_fallos(self):
        results = {
            self.auth.login("nadie", GOOD, hotp(SECRET, 33), 990),
            self.auth.login("ana", "otra clave cualquiera", hotp(SECRET, 33), 990),
            self.auth.login("ana", GOOD, "000000", 990),
        }
        self.assertEqual(results, {GENERIC_ERROR})

    def test_clave_incorrecta_no_gasta_el_codigo(self):
        code = hotp(SECRET, 33)
        self.auth.login("ana", "otra clave cualquiera", code, 990)
        self.assertEqual(self.auth.login("ana", GOOD, code, 991), "OK")

    def test_frena_aunque_la_clave_sea_correcta(self):
        for _ in range(4):
            self.auth.login("ana", "mala", "000000", 990)
        self.assertEqual(self.auth.login("ana", GOOD, hotp(SECRET, 33), 990), "Espera 2 s")
        self.assertEqual(self.auth.login("ana", GOOD, hotp(SECRET, 33), 993), "OK")


# Agrega aquí tu prueba (incremento 2).

if __name__ == "__main__":
    unittest.main()
