"""Triaje de correos sospechosos. Completa los TODO; no cambies las firmas."""

import sys
import unicodedata
from email import policy
from email.message import EmailMessage
from email.parser import BytesParser
from email.utils import parseaddr
from html.parser import HTMLParser
from pathlib import Path
from typing import NamedTuple
from urllib.parse import urlsplit

# TODO 0: reemplaza por dominios ficticios de tu dominio, terminados en .example
TRUSTED = ("banco-andino.example",)
DANGEROUS = (".exe", ".scr", ".js", ".vbs", ".bat", ".html", ".iso")
# TODO 6: agrega al menos cinco expresiones propias de tu dominio, en minúsculas
URGENCY = ["urgente", "suspendida", "en 30 minutos"]

CONFUSABLES = str.maketrans(
    {"а": "a", "е": "e", "о": "o", "р": "p", "с": "c", "0": "o", "1": "l", "3": "e", "5": "s"}
)


class Signal(NamedTuple):
    name: str
    weight: int
    detail: str


# --- Listo: visto en los ejercicios ----------------------------------------------------
class LinkCollector(HTMLParser):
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


def owner(host: str) -> str:
    """Parte registrada del dominio."""
    parts = host.lower().rstrip(".").split(".")
    size = 3 if ".".join(parts[-2:]) in {"com.co", "edu.co", "gov.co", "org.co"} else 2
    return ".".join(parts[-size:])


def skeleton(domain: str) -> str:
    text = unicodedata.normalize("NFKC", domain.lower()).translate(CONFUSABLES)
    return text.replace("rn", "m")


def owner_of_address(header: str) -> str:
    """Dueño del dominio de un encabezado como From; cadena vacía si no hay dirección."""
    host = parseaddr(header)[1].rpartition("@")[2]
    return owner(host) if host else ""


def body_of(message: EmailMessage) -> str:
    body = message.get_body(preferencelist=("html", "plain"))
    return body.get_content() if body else ""


# --- Incremento 1 ----------------------------------------------------------------------
def auth_signal(message: EmailMessage) -> Signal | None:
    # TODO 1: busca "dmarc=fail" en Authentication-Results. Peso 3.
    return None


def reply_to_signal(message: EmailMessage) -> Signal | None:
    # TODO 2: compara el dueño de Reply-To, si existe, con el de From. Peso 2.
    return None


def lookalike_signal(message: EmailMessage) -> Signal | None:
    # TODO 3: el dueño de From no está en TRUSTED, pero comparte skeleton con uno
    # de ellos o contiene su marca (la parte antes del primer punto). Peso 4.
    return None


def link_signal(message: EmailMessage) -> Signal | None:
    collector = LinkCollector()
    collector.feed(body_of(message))
    # TODO 4: para cada enlace cuyo texto empiece por http o www., compara el dueño
    # del texto con el del destino. Pista: urlsplit necesita "//" antes del dominio. Peso 4.
    return None


# --- Incremento 2 ----------------------------------------------------------------------
def attachment_signal(message: EmailMessage) -> Signal | None:
    # TODO 5: algún adjunto termina en una extensión de DANGEROUS. Peso 4.
    return None


def urgency_signal(message: EmailMessage) -> Signal | None:
    # TODO 6: asunto o cuerpo contienen una expresión de URGENCY. Peso 1.
    return None


def level(signals: list[Signal]) -> str:
    # TODO 7: suma los pesos. 5 o más, "alto"; 2 o más, "medio"; si no, "bajo".
    return "bajo"


# --- Listo -----------------------------------------------------------------------------
CHECKS = (auth_signal, reply_to_signal, lookalike_signal, link_signal, attachment_signal, urgency_signal)


def analyze(message: EmailMessage) -> tuple[str, list[Signal]]:
    signals = [signal for check in CHECKS if (signal := check(message))]
    return level(signals), signals


if __name__ == "__main__":
    for name in sys.argv[1:]:
        mail = BytesParser(policy=policy.default).parsebytes(Path(name).read_bytes())
        result, found = analyze(mail)
        print(f"\n{name}: riesgo {result.upper()}")
        for item in found:
            print(f"  +{item.weight} {item.name}: {item.detail.replace('.', '[.]')}")
        if not found:
            print("  Sin señales automáticas. No equivale a seguro.")
