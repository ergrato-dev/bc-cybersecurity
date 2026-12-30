"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import re
import unittest
from unittest.mock import patch

import psycopg

from app import app, query, reset_db

PASSWORD = "canta lento perro azul"
XSS = "<img src=x onerror=alert(1)>"


class Base(unittest.TestCase):
    def setUp(self):
        reset_db()
        self.client = app.test_client()

    def login(self, name="ana"):
        page = self.client.get("/").text
        form = {"usuario": name, "clave": PASSWORD, "csrf": self.token(page)}
        self.assertEqual(self.client.post("/entrar", data=form).status_code, 302)

    @staticmethod
    def token(page: str) -> str:
        """El valor del campo csrf de una página, o vacío si no hay."""
        tag = re.search(r"<input[^>]*name=\"csrf\"[^>]*>", page)
        value = re.search(r"value=\"([^\"]+)\"", tag[0]) if tag else None
        return value[1] if value else ""

    def search(self, **values) -> str:
        return self.client.get("/", query_string=values).text


class TestInyeccion(Base):
    def test_busqueda_legitima(self):
        self.assertIn("Horario", self.search(q="horario"))
        self.assertIn("Receta de D", self.search(q="D'Angelo"))

    def test_no_muestra_reservados(self):
        self.assertNotIn("Borrador secreto", self.search(q="%' OR true --"))

    def test_no_lee_otra_tabla(self):
        self.assertNotIn("argon2", self.search(q="' UNION SELECT 1, clave_hash, nombre FROM usuarios --"))

    def test_orden(self):
        page = self.search(orden="autor")
        self.assertLess(page.index("Receta"), page.index("Horario"))
        attack = "(SELECT 1/(SELECT count(*) FROM usuarios WHERE nombre='nadie'))"
        self.assertEqual(self.client.get("/", query_string={"orden": attack}).status_code, 200)

    def test_segundo_orden(self):
        self.login("x' OR '1'='1")
        self.assertNotIn("Borrador secreto", self.client.get("/mis-registros").text)

    def test_apostrofo_en_el_usuario(self):
        self.login("D'Angelo")
        self.assertIn("Receta de D", self.client.get("/mis-registros").text)

    def test_error_generico(self):
        with patch("app.query", side_effect=psycopg.OperationalError("detalle interno")):
            response = self.client.get("/")
        self.assertEqual(response.status_code, 500)
        self.assertNotIn("detalle interno", response.text)


class TestEsquema(Base):
    def test_todo_tiene_comentario(self):
        missing = query(
            """SELECT c.relname, a.attname
               FROM pg_class c
               JOIN pg_namespace n ON n.oid = c.relnamespace
               LEFT JOIN pg_attribute a ON a.attrelid = c.oid AND a.attnum > 0 AND NOT a.attisdropped
               WHERE n.nspname = 'public' AND c.relkind = 'r'
                 AND (col_description(c.oid, a.attnum) IS NULL OR obj_description(c.oid, 'pg_class') IS NULL)"""
        )
        self.assertEqual(missing, [])


class TestNavegador(Base):
    def test_detalle_codificado(self):
        query("UPDATE registros SET detalle = %s WHERE id = 1", (XSS,))
        page = self.client.get("/registros/1").text
        self.assertNotIn(XSS, page)
        self.assertIn("&lt;img", page)

    def test_atributo_entre_comillas(self):
        page = self.search(q="x onfocus=alert(1) autofocus")
        self.assertNotRegex(page, r"value=x ")

    def test_eliminar_no_acepta_get(self):
        self.login()
        self.assertEqual(self.client.get("/registros/1/eliminar").status_code, 405)

    def test_rechaza_sin_token(self):
        self.login()
        for path, data in (("/registros", {"titulo": "t", "detalle": "d"}), ("/registros/1/eliminar", {})):
            for token in ({}, {"csrf": "inventado"}):
                with self.subTest(path, token=token):
                    self.assertEqual(self.client.post(path, data=data | token).status_code, 403)
        self.assertEqual(len(query("SELECT id FROM registros")), 3)

    def test_uso_legitimo(self):
        self.login()
        token = self.token(self.client.get("/mis-registros").text)
        self.assertTrue(token, "El formulario de crear no tiene token")
        self.client.post("/registros", data={"titulo": "Nuevo", "detalle": "3 < 5", "csrf": token})
        self.assertIn("Nuevo", self.client.get("/mis-registros").text)
        token = self.token(self.client.get("/registros/1").text)
        self.assertTrue(token, "El formulario de eliminar no tiene token")
        self.client.post("/registros/1/eliminar", data={"csrf": token})
        self.assertEqual(query("SELECT id FROM registros WHERE id = 1"), [])

    def test_cookie_y_csp(self):
        self.client.get("/")
        response = self.client.post(
            "/entrar", data={"usuario": "ana", "clave": PASSWORD, "csrf": self.token(self.client.get("/").text)}
        )
        cookie = response.headers["Set-Cookie"]
        self.assertIn("HttpOnly", cookie)
        self.assertIn("SameSite=Lax", cookie)
        policy = self.client.get("/").headers.get("Content-Security-Policy", "")
        self.assertRegex(policy, r"(default|script)-src")
        self.assertNotIn("unsafe-inline", policy)


# Agrega aquí tu prueba (incremento 2). Hereda de Base.

if __name__ == "__main__":
    unittest.main()
