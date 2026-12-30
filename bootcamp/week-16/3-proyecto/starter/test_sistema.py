"""Pruebas del proyecto final. Ejecuta: python -m unittest -v"""

import logging
import unittest
from unittest.mock import patch

import psycopg

from sistema import app, query, reset_db

PASSWORD = "una frase larga de laboratorio"


class Base(unittest.TestCase):
    def setUp(self):
        reset_db()
        logging.disable(logging.CRITICAL)
        self.addCleanup(logging.disable, logging.NOTSET)
        self.client = app.test_client()
        self.register("ana")
        self.register("luis")
        self.ana, self.luis = self.token("ana"), self.token("luis")
        self.of_ana = self.call(self.ana, "POST", "/solicitudes", json={"titulo": "Solicitud de Ana"}).json["id"]
        self.of_luis = self.call(self.luis, "POST", "/solicitudes", json={"titulo": "Privada de Luis"}).json["id"]

    def register(self, name: str, **extra):
        data = {"nombre": name, "correo": f"{name}@example.com", "clave": PASSWORD, **extra}
        return self.client.post("/registro", json=data)

    def login(self, name: str, password: str = PASSWORD):
        return self.client.post("/sesion", json={"nombre": name, "clave": password})

    def token(self, name: str) -> str:
        return self.login(name).json["token"]

    def call(self, token: str, method: str, path: str, **options):
        return self.client.open(path, method=method, headers={"Authorization": f"Bearer {token}"}, **options)


class TestFunciona(Base):
    def test_ver_y_cerrar_la_propia(self):
        path = f"/solicitudes/{self.of_ana}"
        self.assertEqual(self.call(self.ana, "GET", path).json["titulo"], "Solicitud de Ana")
        self.assertEqual(self.call(self.ana, "POST", f"{path}/cerrar").json["estado"], "cerrada")
        self.assertIn("cerrada", self.call(self.ana, "GET", f"{path}/pagina").text)

    def test_admin_ve_todas(self):
        query("UPDATE usuarios SET rol = 'admin' WHERE nombre = 'ana'")
        self.assertEqual(self.call(self.ana, "GET", f"/solicitudes/{self.of_luis}").status_code, 200)

    def test_buscar(self):
        self.call(self.ana, "POST", "/solicitudes", json={"titulo": "Otra cosa"})
        found = self.call(self.ana, "GET", "/buscar", query_string={"q": "solicitud"}).json
        self.assertEqual([row["id"] for row in found], [self.of_ana])

    def test_sin_sesion(self):
        self.assertEqual(self.client.get("/mis-datos").status_code, 401)
        self.assertEqual(self.call("inventado", "GET", "/mis-datos").status_code, 401)

    def test_esquema_documentado(self):
        missing = query(
            """SELECT c.relname, a.attname
               FROM pg_class c
               JOIN pg_namespace n ON n.oid = c.relnamespace
               LEFT JOIN pg_attribute a ON a.attrelid = c.oid AND a.attnum > 0 AND NOT a.attisdropped
               WHERE n.nspname = 'public' AND c.relname IN ('usuarios', 'sesiones', 'solicitudes', 'auditoria')
                 AND (col_description(c.oid, a.attnum) IS NULL OR obj_description(c.oid, 'pg_class') IS NULL)"""
        )
        self.assertEqual(missing, [])


class TestSeguridad(Base):
    def test_claves_con_argon2(self):
        hashes = [row["clave_hash"] for row in query("SELECT clave_hash FROM usuarios")]
        self.assertTrue(all(value.startswith("$argon2id$") for value in hashes))
        self.assertEqual(len(set(hashes)), 2)  # Misma clave, distinta sal.

    def test_registro_no_elige_rol(self):
        self.register("eva", rol="admin")
        self.assertEqual(query("SELECT nombre FROM usuarios WHERE rol = 'admin'"), [])

    def test_mismo_mensaje(self):
        wrong, unknown = self.login("ana", "incorrecta"), self.login("nadie", "incorrecta")
        self.assertEqual((wrong.status_code, wrong.data), (401, unknown.data))

    def test_limite_de_intentos(self):
        for _ in range(5):
            self.assertEqual(self.login("ana", "incorrecta").status_code, 401)
        self.assertEqual(self.login("ana").status_code, 429)  # Ni siquiera con la correcta.
        self.assertEqual(self.login("luis").status_code, 201)
        query("UPDATE auditoria SET momento = momento - interval '61 seconds'")
        self.assertEqual(self.login("ana").status_code, 201)

    def test_sesion_impredecible(self):
        self.assertNotIn("ana", self.ana)
        self.assertGreaterEqual(len(self.ana), 32)
        self.assertNotIn(self.ana, [row["token"] for row in query("SELECT token FROM sesiones")])

    def test_sesion_vence(self):
        query("UPDATE sesiones SET vence = now() - interval '1 second' WHERE usuario = 'ana'")
        self.assertEqual(self.call(self.ana, "GET", "/mis-datos").status_code, 401)

    def test_mis_datos(self):
        data = self.call(self.ana, "GET", "/mis-datos").json
        self.assertEqual(data, {"nombre": "ana", "correo": "ana@example.com", "rol": "cliente"})

    def test_solicitud_ajena(self):
        for suffix in ("", "/pagina"):
            foreign = self.call(self.ana, "GET", f"/solicitudes/{self.of_luis}{suffix}")
            missing = self.call(self.ana, "GET", f"/solicitudes/9999{suffix}")
            with self.subTest(suffix):
                self.assertEqual((foreign.status_code, foreign.data), (404, missing.data))

    def test_busqueda_sin_inyeccion(self):
        response = self.call(self.ana, "GET", "/buscar", query_string={"q": "' OR 1=1 --"})
        self.assertEqual((response.status_code, response.json), (200, []))

    def test_pagina_escapada(self):
        created = self.call(self.ana, "POST", "/solicitudes", json={"titulo": "<b>hola</b>"}).json["id"]
        text = self.call(self.ana, "GET", f"/solicitudes/{created}/pagina").text
        self.assertNotIn("<b>", text)
        self.assertIn("&lt;b&gt;", text)

    def test_error_generico(self):
        with patch("sistema.query", side_effect=psycopg.OperationalError("detalle interno")):
            response = self.call(self.ana, "GET", "/mis-datos")
        self.assertEqual(response.status_code, 500)
        self.assertNotIn("detalle interno", response.text)

    def test_auditoria(self):
        self.login("ana", "incorrecta")
        self.call(self.ana, "GET", f"/solicitudes/{self.of_luis}")
        denied = query("SELECT accion, usuario, solicitud_id FROM auditoria WHERE NOT permitido ORDER BY id")
        self.assertEqual(
            [tuple(row.values()) for row in denied], [("login", "ana", None), ("ver", "ana", self.of_luis)]
        )

    def test_cabeceras(self):
        headers = self.call(self.ana, "GET", f"/solicitudes/{self.of_ana}/pagina").headers
        self.assertIn("default-src", headers.get("Content-Security-Policy", ""))
        self.assertEqual(headers.get("X-Content-Type-Options"), "nosniff")


# Agrega aquí la prueba de la falla que encontraste (incremento 2). Hereda de Base.

if __name__ == "__main__":
    unittest.main()
