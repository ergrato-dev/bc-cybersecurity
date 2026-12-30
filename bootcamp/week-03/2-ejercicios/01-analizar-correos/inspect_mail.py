"""Muestra las señales técnicas de un correo .eml. No abre enlaces ni adjuntos."""

import sys
from email import policy
from email.parser import BytesParser
from email.utils import parseaddr
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


class LinkCollector(HTMLParser):
    """Guarda pares (destino, texto visible) de cada enlace."""

    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []
        self._href: str | None = None
        self._text = ""

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href, self._text = dict(attrs).get("href") or "", ""

    def handle_data(self, data):
        if self._href is not None:
            self._text += data

    def handle_endtag(self, tag):
        if tag == "a" and self._href is not None:
            self.links.append((self._href, self._text.strip()))
            self._href = None


def domain_of(address: str) -> str:
    """Dominio de una dirección de correo."""
    return parseaddr(address)[1].rpartition("@")[2].lower()


def defang(text: str) -> str:
    """Neutraliza una dirección para escribirla en un reporte sin riesgo de clic."""
    # Paso 3: además de cambiar http por hxxp, reemplaza cada punto por [.]
    return text.replace("http", "hxxp")


def inspect(path: Path) -> None:
    message = BytesParser(policy=policy.default).parsebytes(path.read_bytes())
    print(f"\n=== {path.name} ===")
    for header in ("From", "Reply-To", "Return-Path", "Subject", "Authentication-Results"):
        print(f"{header + ':':<24}{message.get(header, '(no tiene)')}")

    sender = domain_of(message["From"])
    reply = domain_of(message.get("Reply-To", ""))
    # Paso 4: avisa si hay Reply-To y su dominio es distinto al de From.

    body = message.get_body(preferencelist=("html", "plain"))
    collector = LinkCollector()
    collector.feed(body.get_content() if body else "")
    for href, text in collector.links:
        print(f"Enlace:  dice {defang(text)!r}")
        print(f"         va a {defang(urlsplit(href).hostname or href)!r}")
    for attachment in message.iter_attachments():
        print("Adjunto:", attachment.get_filename())


if __name__ == "__main__":
    for name in sys.argv[1:]:
        inspect(Path(name))
