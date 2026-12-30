"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import logging
import unittest
from unittest.mock import patch

from app import LIMIT, app, query, reset_db
from policy import can, editable_fields, visible_fields

ROLES = {"ana": "cliente", "eva": "empleado", "jefa": "admin", "raro": "practicante"}
OWN = {"id": 1, "dueno": "ana", "estado": "abierto"}
CLOSED = {"id": 2, "dueno": "ana", "estado": "cerrado"}
OTHER = {"id": 3, "dueno": "luis", "estado": "abierto"}


def person(name: str) -> dict:
    return {"nombre": name, "rol": ROLES[name]}


class TestPolitica(unittest.TestCase):
    def test_matriz(self):
        allowed = {
            ("ana", "ver"): [OWN, CLOSED],
            ("ana", "editar"): [OWN],
            ("ana", "eliminar"): [],
            ("eva", "ver"): [OWN, CLOSED, OTHER],
            ("eva", "editar"): [OWN, CLOSED, OTHER],
            ("eva", "eliminar"): [],
            ("jefa", "ver"): [OWN, CLOSED, OTHER],
            ("jefa", "editar"): [OWN, CLOSED, OTHER],
            ("jefa", "eliminar"): [OWN, CLOSED, OTHER],
        }
        for (name, action), records in allowed.items():
            for record in (OWN, CLOSED, OTHER):
                with self.subTest(name=name, action=action, record=record["id"]):
                    self.assertIs(can(person(name), action, record), record in records)

    def test_niega_lo_desconocido(self):
        for name in ("ana", "eva", "jefa"):
            self.assertFalse(can(person(name), "exportar", OWN))
        self.assertFalse(can(person("raro"), "ver", OWN))
        self.assertEqual(len(visible_fields(person("raro"))), 0)
        self.assertEqual(len(editable_fields(person("raro"))), 0)

    def test_campos(self):
        self.assertNotIn("nota_interna", visible_fields(person("ana")))
        self.assertIn("nota_interna", visible_fields(person("eva")))
        self.assertEqual(set(editable_fields(person("ana"))), {"titulo"})
        self.assertEqual(set(editable_fields(person("jefa"))), {"titulo", "estado", "nota_interna"})


class Base(unittest.TestCase):
    def setUp(self):
        reset_db()
        self.client = app.test_client()

    def call(self, name: str, method: str = "GET", path: str = "", **options):
        headers = {"Authorization": f"Bearer token-{name}"}
        return self.client.open(f"/registros{path}", method=method, headers=headers, **options)

    def status(self, *arguments, **options) -> int:
        return self.call(*arguments, **options).status_code


class TestRutas(Base):
    def test_sesion(self):
        self.assertEqual(self.status("inventado"), 401)
        self.assertEqual(self.status("vencido"), 401)

    def test_ver(self):
        self.assertEqual(self.status("ana", "GET", "/1"), 200)
        self.assertEqual(self.status("eva", "GET", "/3"), 200)

    def test_ajeno_igual_a_inexistente(self):
        for method in ("GET", "PATCH", "DELETE"):
            foreign = self.call("ana", method, "/3", json={"titulo": "x"})
            missing = self.call("ana", method, "/999", json={"titulo": "x"})
            with self.subTest(method):
                self.assertEqual((foreign.status_code, foreign.data), (404, missing.data))
        self.assertEqual(query("SELECT titulo FROM registros WHERE id = 3")[0]["titulo"], "Solicitud de Luis")

    def test_visible_pero_no_permitido(self):
        self.assertEqual(self.status("ana", "PATCH", "/2", json={"titulo": "x"}), 403)
        self.assertEqual(self.status("ana", "DELETE", "/1"), 403)
        self.assertEqual(self.status("eva", "DELETE", "/1"), 403)

    def test_lista(self):
        self.assertEqual([row["id"] for row in self.call("ana").json], [1, 2])
        self.assertEqual(len(self.call("eva").json), 3)
        self.assertEqual(self.call("raro").json, [])

    def test_admin_elimina(self):
        self.assertEqual(self.status("jefa", "DELETE", "/3"), 204)
        self.assertEqual(self.status("jefa", "GET", "/3"), 404)


class TestControles(Base):
    def test_campos_de_salida(self):
        for data in (self.call("ana", "GET", "/1").json, self.call("ana").json[0]):
            self.assertNotIn("nota_interna", data)
        self.assertNotIn("nota_interna", self.call("ana", "PATCH", "/1", json={"titulo": "Nuevo"}).json)
        self.assertIn("nota_interna", self.call("eva", "GET", "/1").json)

    def test_campos_de_entrada(self):
        for field, value in (("estado", "cerrado"), ("dueno", "luis"), ("id", 50), ("inventado", 1)):
            with self.subTest(field):
                self.assertEqual(self.status("ana", "PATCH", "/1", json={"titulo": "x", field: value}), 400)
        self.assertEqual(self.status("jefa", "PATCH", "/1", json={"dueno": "luis"}), 400)
        self.assertEqual(query("SELECT titulo FROM registros WHERE id = 1")[0]["titulo"], "Solicitud de Ana")
        self.assertEqual(self.status("eva", "PATCH", "/1", json={"estado": "cerrado"}), 200)

    def test_limite_por_usuario(self):
        with patch("time.monotonic", return_value=1000.0):
            self.assertEqual({self.status("ana") for _ in range(LIMIT)}, {200})
            self.assertEqual(self.status("ana"), 429)
            self.assertEqual(self.status("luis"), 200)
        with patch("time.monotonic", return_value=1061.0):
            self.assertEqual(self.status("ana"), 200)

    def test_auditoria(self):
        self.call("ana", "GET", "/1")
        self.call("ana", "GET", "/3")
        self.call("eva", "DELETE", "/1")
        rows = query("SELECT usuario, accion, registro_id, permitido FROM auditoria ORDER BY id")
        self.assertEqual(
            [tuple(row.values()) for row in rows],
            [("ana", "ver", 1, True), ("ana", "ver", 3, False), ("eva", "eliminar", 1, False)],
        )

    def test_falla_cerrado(self):
        logging.disable(logging.CRITICAL)
        self.addCleanup(logging.disable, logging.NOTSET)
        with patch("app.can", side_effect=RuntimeError("servicio de permisos caído")):
            for path in ("", "/1"):
                response = self.call("jefa", "GET", path)
                with self.subTest(path):
                    self.assertEqual(response.status_code, 500)
                    self.assertNotIn("Solicitud", response.text)
                    self.assertNotIn("permisos", response.text)

    def test_esquema_documentado(self):
        missing = query(
            """SELECT c.relname, a.attname
               FROM pg_class c
               JOIN pg_namespace n ON n.oid = c.relnamespace
               LEFT JOIN pg_attribute a ON a.attrelid = c.oid AND a.attnum > 0 AND NOT a.attisdropped
               WHERE n.nspname = 'public' AND c.relkind = 'r'
                 AND (col_description(c.oid, a.attnum) IS NULL OR obj_description(c.oid, 'pg_class') IS NULL)"""
        )
        self.assertEqual(missing, [])


# Agrega aquí tu prueba (incremento 2). Hereda de Base.

if __name__ == "__main__":
    unittest.main()
