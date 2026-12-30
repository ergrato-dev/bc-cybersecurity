"""Audita la conexión TLS de un sitio. Completa los TODO; no cambies las firmas."""

import re
import socket
import ssl
import sys
from datetime import datetime, timezone

MIN_DAYS = 15
MIN_HSTS = 15_552_000  # 180 días, en segundos.


def days_left(certificate: dict) -> int:
    """Lista: días completos hasta el vencimiento."""
    expires = ssl.cert_time_to_seconds(certificate["notAfter"])
    return int((expires - datetime.now(timezone.utc).timestamp()) // 86400)


def parse_hsts(response: str) -> int | None:
    """Lista: segundos de max-age, o None si la cabecera no está."""
    match = re.search(r"^strict-transport-security:.*?max-age=\"?(\d+)", response, re.I | re.M)
    return int(match[1]) if match else None


def read_headers(connection: ssl.SSLSocket, host: str) -> str:
    """Lista: pide solo las cabeceras de la página principal."""
    request = f"HEAD / HTTP/1.1\r\nHost: {host}\r\nConnection: close\r\nUser-Agent: tls-audit\r\n\r\n"
    connection.sendall(request.encode())
    data = b""
    while b"\r\n\r\n" not in data and (chunk := connection.recv(4096)):
        data += chunk
    return data.decode("latin-1")


def inspect(host: str, port: int = 443, ca_file: str | None = None, address: str | None = None) -> dict:
    """Devuelve {"trusted", "error", "version", "days_left", "hsts"}.

    address permite conectarse a otra dirección sin cambiar el nombre que se verifica.
    """
    report = {"trusted": False, "error": None, "version": None, "days_left": None, "hsts": None}
    # TODO 1: crea el contexto con ssl.create_default_context(cafile=ca_file).
    # TODO 2: conéctate a (address or host, port) con timeout=5 y envuelve el socket
    #         con server_hostname=host.
    # TODO 3: si todo va bien, completa trusted, version, days_left (getpeercert) y
    #         hsts (read_headers y parse_hsts).
    # TODO 4: si ocurre ssl.SSLCertVerificationError, guarda error.verify_message en "error".
    return report


def evaluate(report: dict) -> list[str]:
    """Un texto por hallazgo. Un certificado no confiable es el único hallazgo posible."""
    # TODO 5: si no es confiable, devuelve solo ["certificado: <error>"].
    # TODO 6: "vencimiento: ..." si quedan menos de MIN_DAYS días.
    # TODO 7: "version: ..." si no es "TLSv1.3" ni "TLSv1.2".
    # TODO 8: "hsts: ..." si falta o es menor que MIN_HSTS.
    return []


if __name__ == "__main__":
    result = inspect(sys.argv[1])
    print(result)
    print("\n".join(evaluate(result)) or "Sin hallazgos")
