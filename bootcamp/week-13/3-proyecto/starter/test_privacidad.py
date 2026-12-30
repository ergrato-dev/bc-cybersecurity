"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import hashlib
import unittest
from datetime import date

import psycopg

from privacidad import authorize, connect, erase, export, pseudonym, purge, recipients, reset_db, revoke, statistics


def rows(statement: str) -> list[dict]:
    with connect() as connection:
        return connection.execute(statement).fetchall()


class Base(unittest.TestCase):
    def setUp(self):
        reset_db()


class TestDerechos(Base):
    def test_solo_autorizacion_vigente(self):
        self.assertEqual(recipients("publicidad"), ["luis@example.com", "sara@example.com"])

    def test_la_finalidad_no_se_amplia(self):
        self.assertEqual(recipients("soporte"), ["ana@example.com"])
        self.assertEqual(recipients("venta a terceros"), [])

    def test_autorizar_no_repite(self):
        authorize(3, "publicidad", "v2")
        authorize(3, "publicidad", "v2")
        self.assertIn("marta@example.com", recipients("publicidad"))
        self.assertEqual(len(rows("SELECT id FROM autorizaciones WHERE titular_id = 3")), 1)

    def test_revocar_conserva_la_prueba(self):
        revoke(2, "publicidad")
        self.assertNotIn("luis@example.com", recipients("publicidad"))
        stored = rows("SELECT version_texto, revocada FROM autorizaciones WHERE titular_id = 2")
        self.assertEqual(len(stored), 1)
        self.assertIsNotNone(stored[0]["revocada"])

    def test_volver_a_autorizar(self):
        authorize(1, "publicidad", "v2")
        self.assertIn("ana@example.com", recipients("publicidad"))
        self.assertEqual(len(rows("SELECT id FROM autorizaciones WHERE titular_id = 1")), 3)

    def test_revocar_no_cambia_la_fecha_anterior(self):
        revoke(1, "publicidad")
        stored = rows("SELECT revocada::date AS dia FROM autorizaciones WHERE titular_id = 1 AND finalidad = 'publicidad'")
        self.assertEqual(stored, [{"dia": date(2026, 3, 1)}])

    def test_consulta_completa(self):
        data = export(1)
        self.assertEqual(data["titular"]["correo"], "ana@example.com")
        self.assertEqual({item["finalidad"] for item in data["autorizaciones"]}, {"soporte", "publicidad"})
        self.assertEqual(sorted(item["id"] for item in data["compras"]), [1, 2])
        with self.assertRaises(LookupError):
            export(99)

    def test_supresion(self):
        erase(1)
        self.assertEqual(rows("SELECT id FROM titulares WHERE id = 1"), [])
        self.assertEqual(rows("SELECT id FROM autorizaciones WHERE titular_id = 1"), [])
        kept = rows("SELECT id, titular_id, valor FROM compras WHERE id IN (1, 2) ORDER BY id")
        self.assertEqual([tuple(row.values()) for row in kept], [(1, None, 45000), (2, None, 30000)])
        with self.assertRaises(LookupError):
            erase(1)

    def test_supresion_todo_o_nada(self):
        with connect() as connection:  # Otra tabla impide el último paso.
            connection.execute("CREATE TABLE bloqueo (titular_id integer REFERENCES titulares (id))")
            connection.execute("INSERT INTO bloqueo VALUES (1)")
        self.addCleanup(lambda: connect().execute("DROP TABLE bloqueo").connection.commit())
        with self.assertRaises(psycopg.errors.ForeignKeyViolation):
            erase(1)
        self.assertEqual(len(export(1)["compras"]), 2)


class TestPublicacion(Base):
    def test_plazo_de_conservacion(self):
        self.assertEqual(purge(date(2016, 12, 30)), 1)
        self.assertEqual([row["id"] for row in rows("SELECT id FROM compras ORDER BY id")], [1, 3])
        self.assertEqual(purge(date(2016, 12, 30)), 0)

    def test_seudonimo(self):
        value = pseudonym("ana@example.com", b"clave-1")
        self.assertRegex(value, r"^[0-9a-f]{64}$")
        self.assertEqual(value, pseudonym("  ANA@example.com ", b"clave-1"))
        self.assertNotEqual(value, pseudonym("ana@example.com", b"clave-2"))
        self.assertNotEqual(value, hashlib.sha256(b"ana@example.com").hexdigest())

    def test_estadisticas_sin_grupos_pequenos(self):
        self.assertEqual(statistics(5), [{"municipio": "Tunja", "decada": 1990, "personas": 5}])

    def test_estadisticas_completas(self):
        groups = {(row["municipio"], row["decada"]): row["personas"] for row in statistics(1)}
        self.assertEqual(groups, {("Tunja", 1990): 5, ("Tunja", 1980): 1, ("Nobsa", 1990): 1})

    def test_esquema_documentado(self):
        missing = rows(
            """SELECT c.relname, a.attname
               FROM pg_class c
               JOIN pg_namespace n ON n.oid = c.relnamespace
               LEFT JOIN pg_attribute a ON a.attrelid = c.oid AND a.attnum > 0 AND NOT a.attisdropped
               WHERE n.nspname = 'public' AND c.relname IN ('titulares', 'autorizaciones', 'compras')
                 AND (col_description(c.oid, a.attnum) IS NULL OR obj_description(c.oid, 'pg_class') IS NULL)"""
        )
        self.assertEqual(missing, [])


# Agrega aquí tu prueba (incremento 2). Hereda de Base.

if __name__ == "__main__":
    unittest.main()
