"""Pruebas del proyecto. Ejecuta: python -m unittest -v"""

import unittest
from email.message import EmailMessage
from unittest.mock import patch

import triage
from triage import (
    Signal,
    analyze,
    attachment_signal,
    auth_signal,
    level,
    link_signal,
    lookalike_signal,
    reply_to_signal,
    urgency_signal,
)


def mail(sender="ana@banco-andino.example", subject="Hola", html="<p>Hola</p>", reply=None, dmarc="pass"):
    message = EmailMessage()
    message["From"] = sender
    message["Subject"] = subject
    message["Authentication-Results"] = f"mx.example; spf=pass; dkim=pass; dmarc={dmarc}"
    if reply:
        message["Reply-To"] = reply
    message.set_content(html, subtype="html")
    return message


@patch.object(triage, "TRUSTED", ("banco-andino.example",))
class TestIdentidad(unittest.TestCase):
    def test_dmarc(self):
        self.assertIsNone(auth_signal(mail()))
        self.assertEqual(auth_signal(mail(dmarc="fail")).weight, 3)

    def test_reply_to(self):
        self.assertIsNone(reply_to_signal(mail()))
        self.assertIsNone(reply_to_signal(mail(reply="x@soporte.banco-andino.example")))
        self.assertEqual(reply_to_signal(mail(reply="x@otro.example")).weight, 2)

    def test_imitacion(self):
        self.assertIsNone(lookalike_signal(mail()))
        self.assertIsNone(lookalike_signal(mail("a@avisos.banco-andino.example")))
        self.assertIsNone(lookalike_signal(mail("a@biblioteca.example")))
        self.assertEqual(lookalike_signal(mail("a@banc0-andino.example")).weight, 4)
        self.assertEqual(lookalike_signal(mail("a@banco-andino-soporte.example")).weight, 4)

    def test_enlace(self):
        safe = '<a href="https://banco-andino.example/x">www.banco-andino.example</a>'
        words = '<a href="https://otro.example/x">Ver horario</a>'
        bad = '<a href="https://banco-andino.example.otro.example/x">https://banco-andino.example</a>'
        self.assertIsNone(link_signal(mail(html=safe)))
        self.assertIsNone(link_signal(mail(html=words)))
        self.assertEqual(link_signal(mail(html=bad)).weight, 4)

    def test_dominios_propios(self):
        source = open(triage.__file__, encoding="utf-8").read()
        self.assertGreaterEqual(source.count(".example\""), 3, "Define al menos tres dominios de confianza")


class TestContenido(unittest.TestCase):
    def test_adjunto(self):
        message = mail()
        message.add_attachment(b"x", maintype="application", subtype="pdf", filename="guia.pdf")
        self.assertIsNone(attachment_signal(message))
        message.add_attachment(b"x", maintype="application", subtype="octet-stream", filename="Guia.pdf.EXE")
        self.assertEqual(attachment_signal(message).weight, 4)

    def test_urgencia(self):
        self.assertIsNone(urgency_signal(mail()))
        self.assertEqual(urgency_signal(mail(subject="URGENTE")).weight, 1)
        self.assertGreaterEqual(len(triage.URGENCY), 8, "Agrega al menos cinco expresiones")

    def test_niveles(self):
        for weight, expected in ((0, "bajo"), (1, "bajo"), (2, "medio"), (4, "medio"), (5, "alto")):
            self.assertEqual(level([Signal("x", weight, "")]), expected)

    @patch.object(triage, "TRUSTED", ("banco-andino.example",))
    def test_completo(self):
        self.assertEqual(analyze(mail())[0], "bajo")
        result, signals = analyze(mail("a@banc0-andino.example", "URGENTE", dmarc="fail"))
        self.assertEqual((result, len(signals)), ("alto", 3))


# Agrega aquí tu prueba (incremento 2).

if __name__ == "__main__":
    unittest.main()
