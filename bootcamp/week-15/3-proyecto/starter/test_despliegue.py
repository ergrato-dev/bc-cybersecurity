"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import json
import unittest
from pathlib import Path

from auditar import audit, audit_service
from compuerta import RECORDS, Denied, Gateway, safe_output

SAFE = {
    "image": "registro.example:5000/api:1.4.2",
    "user": "10001:10001",
    "cap_drop": ["ALL"],
    "security_opt": ["no-new-privileges:true"],
    "read_only": True,
    "mem_limit": "268435456",
    "ports": [{"target": 8000, "published": "8000", "host_ip": "127.0.0.1"}],
    "environment": {"IDIOMA": "es", "POSTGRES_PASSWORD_FILE": "/run/secrets/clave"},
    "volumes": [{"type": "volume", "source": "datos", "target": "/datos"}],
}


class TestAuditor(unittest.TestCase):
    def test_seguro(self):
        self.assertEqual(audit_service(SAFE), set())
        self.assertEqual(audit({"services": {"api": SAFE}}), {})

    def test_cada_problema(self):
        cases = [
            ("privilegiado", {"privileged": True}),
            ("socket-docker", {"volumes": [{"type": "bind", "source": "/var/run/docker.sock", "target": "/x"}]}),
            ("root", {"user": "root"}),
            ("root", {"user": "0:0"}),
            ("root", {"user": None}),
            ("capacidades", {"cap_drop": ["NET_RAW"]}),
            ("capacidades", {"cap_drop": None}),
            ("escalada", {"security_opt": None}),
            ("escritura", {"read_only": None}),
            ("memoria", {"mem_limit": None}),
            ("version", {"image": "postgres"}),
            ("version", {"image": "postgres:latest"}),
            ("version", {"image": "registro.example:5000/api"}),
            ("puerto-publico", {"ports": [{"target": 80, "published": "80"}]}),
            ("puerto-publico", {"ports": [{"target": 80, "published": "80", "host_ip": "0.0.0.0"}]}),
            ("secreto-en-entorno", {"environment": {"API_TOKEN": "x"}}),
            ("secreto-en-entorno", {"environment": {"clave_base": "x"}}),
        ]
        for problem, change in cases:
            service = {key: value for key, value in {**SAFE, **change}.items() if value is not None}
            with self.subTest(problem=problem, change=change):
                self.assertEqual(audit_service(service), {problem})

    def test_resumen_como_version(self):
        self.assertEqual(audit_service({**SAFE, "image": "postgres@sha256:" + "a" * 64}), set())


class TestDespliegue(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((Path(__file__).parent / "compose.json").read_text())

    def test_sin_hallazgos(self):
        self.assertEqual(audit(self.config), {})

    def test_conserva_los_servicios(self):
        self.assertLessEqual({"api", "db"}, set(self.config["services"]))


def ask(tool: str, **arguments) -> dict:
    return {"herramienta": tool, "argumentos": arguments}


class TestCompuerta(unittest.TestCase):
    def gateway(self, user: str, answer: bool = True, **options) -> Gateway:
        self.confirmed: list[dict] = []
        return Gateway(user, lambda call: self.confirmed.append(call) or answer, **options)

    def denied(self, gateway: Gateway, call: dict) -> str:
        with self.assertRaises(Denied) as context:
            gateway.run(call)
        return str(context.exception)

    def test_consulta_propia(self):
        self.assertIn("Ana", self.gateway("ana").run(ask("consultar", id=81)))
        self.assertIn("Luis", self.gateway("eva").run(ask("consultar", id=82)))
        self.assertEqual(self.confirmed, [])

    def test_ajeno_igual_a_inexistente(self):
        gateway = self.gateway("ana")
        self.assertEqual(self.denied(gateway, ask("consultar", id=82)), self.denied(gateway, ask("consultar", id=999)))

    def test_herramienta_y_rol(self):
        self.denied(self.gateway("eva"), ask("ejecutar_sql", texto="SELECT 1"))
        self.denied(self.gateway("eva"), {})
        gateway = self.gateway("ana")
        self.denied(gateway, ask("enviar", a="ana@example.com", texto="hola"))
        self.assertEqual((gateway.sent, self.confirmed), ([], []))

    def test_argumentos(self):
        for arguments in ({}, {"id": "81"}, {"id": True}, {"id": 81, "rol": "empleado"}, {"numero": 81}):
            with self.subTest(arguments):
                self.denied(self.gateway("ana"), ask("consultar", **arguments))
        self.denied(self.gateway("ana"), {"herramienta": "consultar", "argumentos": None})

    def test_destinatario_y_confirmacion(self):
        gateway = self.gateway("eva")
        self.denied(gateway, ask("enviar", a="ladron@otro.example", texto="datos"))
        self.assertEqual(self.confirmed, [])  # No se molesta a la persona con algo prohibido.
        call = ask("enviar", a="ana@example.com", texto="Tu pedido va en camino")
        gateway.run(call)
        self.assertEqual(self.confirmed, [call])
        self.assertEqual(gateway.sent, [call["argumentos"]])

    def test_sin_confirmar_no_envia(self):
        gateway = self.gateway("eva", answer=False)
        self.denied(gateway, ask("enviar", a="ana@example.com", texto="hola"))
        self.assertEqual(gateway.sent, [])

    def test_limite_cuenta_los_rechazos(self):
        gateway = self.gateway("ana", limit=3)
        for number in (82, 81, 82):
            try:
                gateway.run(ask("consultar", id=number))
            except Denied:
                pass
        self.denied(gateway, ask("consultar", id=81))
        self.assertEqual([allowed for _, allowed in gateway.log], [False, True, False, False])

    def test_salida(self):
        text = safe_output('<img src="http://otro.example/x?d=1"> CLAVE-ABCD1234EF')
        self.assertNotIn("<img", text)
        self.assertNotIn("ABCD1234", text)
        self.assertIn("[oculto]", text)

    def test_la_consulta_usa_la_salida_segura(self):
        original = RECORDS[81]["texto"]
        self.addCleanup(RECORDS[81].update, texto=original)
        RECORDS[81]["texto"] = "<b>hola</b>"
        self.assertNotIn("<b>", self.gateway("ana").run(ask("consultar", id=81)))


# Agrega aquí tu prueba (incremento 2).

if __name__ == "__main__":
    unittest.main()
