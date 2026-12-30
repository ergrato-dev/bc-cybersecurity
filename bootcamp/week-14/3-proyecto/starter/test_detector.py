"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path

from detector import affected, brute_force, burst, chained_hash, compromised, enumeration, first_broken, load, spraying

EVENTS = load((Path(__file__).parent / "eventos.jsonl").read_text())
START = datetime(2026, 1, 1, tzinfo=UTC)


def make(rows: list[tuple]) -> list[dict]:
    """(segundo, ip, usuario, accion, objeto, resultado) -> eventos encadenados."""
    events, previous = [], ""
    for second, ip, user, action, target, result in rows:
        event = {
            "momento": START + timedelta(seconds=second),
            "ip": ip, "usuario": user, "accion": action, "objeto": target, "resultado": result,
        }
        event["hash"] = previous = chained_hash(previous, event)
        events.append(event)
    return events


class TestCadena(unittest.TestCase):
    def setUp(self):
        self.events = make([(n, "192.0.2.1", "ana", "ver", str(n), "exito") for n in range(6)])

    def test_integra(self):
        self.assertIsNone(first_broken(self.events))
        self.assertIsNone(first_broken(EVENTS))
        self.assertIsNone(first_broken([]))

    def test_cambiada(self):
        self.events[2]["usuario"] = "luis"
        self.assertEqual(first_broken(self.events), 2)

    def test_eliminada(self):
        del self.events[3]
        self.assertEqual(first_broken(self.events), 3)

    def test_primera_eliminada(self):
        del self.events[0]
        self.assertEqual(first_broken(self.events), 0)


class TestReglas(unittest.TestCase):
    def test_burst(self):
        events = make([(n * 60, "192.0.2.1", f"u{n}", "login", "", "fallo") for n in range(6)])
        self.assertTrue(burst(events, "usuario", 6, 5))  # Del minuto 0 al 5, incluido.
        self.assertFalse(burst(events, "usuario", 6, 4))
        self.assertFalse(burst(events, "ip", 2, 5))  # Valores distintos, no eventos.
        self.assertFalse(burst([], "ip", 1, 5))

    def test_burst_en_medio(self):
        seconds = [0, 4000, 4010, 4020, 9000]
        events = make([(second, "192.0.2.1", f"u{second}", "login", "", "fallo") for second in seconds])
        self.assertTrue(burst(events, "usuario", 3, 1))

    def test_fuerza_bruta(self):
        attack = make([(n * 10, f"192.0.2.{n}", "ana", "login", "", "fallo") for n in range(10)])
        self.assertEqual(brute_force(attack), {"ana"})  # Aunque venga de muchas IP.
        slow = make([(n * 60, "192.0.2.1", "ana", "login", "", "fallo") for n in range(10)])
        self.assertEqual(brute_force(slow), set())
        successful = make([(n, "192.0.2.1", "ana", "login", "", "exito") for n in range(10)])
        self.assertEqual(brute_force(successful), set())

    def test_rociado(self):
        attack = make([(n * 30, "192.0.2.9", f"u{n}", "login", "", "fallo") for n in range(10)])
        self.assertEqual(spraying(attack), {"192.0.2.9"})
        self.assertEqual(brute_force(attack), set())
        same = make([(n * 30, "192.0.2.9", "ana", "login", "", "fallo") for n in range(10)])
        self.assertEqual(spraying(same), set())

    def test_recorrido(self):
        attack = make([(n, "192.0.2.9", "ana", "ver", str(n), "exito") for n in range(20)])
        self.assertEqual(enumeration(attack), {"192.0.2.9"})
        reload = make([(n, "192.0.2.9", "ana", "ver", "7", "exito") for n in range(50)])
        self.assertEqual(enumeration(reload), set())
        denied = make([(n, "192.0.2.9", "ana", "ver", str(n), "fallo") for n in range(50)])
        self.assertEqual(enumeration(denied), set())

    def test_registro_real(self):
        self.assertEqual(brute_force(EVENTS), set())
        self.assertEqual(spraying(EVENTS), {"203.0.113.50"})
        self.assertEqual(enumeration(EVENTS), {"198.51.100.88"})


class TestRespuesta(unittest.TestCase):
    ROWS = [
        (0, "203.0.113.1", "ana", "login", "", "fallo"),
        (1, "203.0.113.1", "luis", "login", "", "exito"),
        (2, "203.0.113.1", "luis", "ver", "5", "exito"),
        (3, "203.0.113.1", "luis", "ver", "6", "fallo"),
        (4, "203.0.113.1", "luis", "exportar", "7", "exito"),
        (5, "192.0.2.1", "ana", "login", "", "exito"),
        (6, "192.0.2.1", "ana", "ver", "8", "exito"),
    ]

    def test_cuentas(self):
        self.assertEqual(compromised(make(self.ROWS), {"203.0.113.1"}), {"luis"})
        self.assertEqual(compromised(make(self.ROWS), set()), set())

    def test_afectados(self):
        self.assertEqual(affected(make(self.ROWS), {"203.0.113.1"}), {"5", "7"})

    def test_registro_real(self):
        suspects = {"203.0.113.50", "198.51.100.88"}
        self.assertEqual(compromised(EVENTS, suspects), {"luis"})
        self.assertEqual(len(affected(EVENTS, suspects)), 45)


# Agrega aquí tu prueba (incremento 2).

if __name__ == "__main__":
    unittest.main()
