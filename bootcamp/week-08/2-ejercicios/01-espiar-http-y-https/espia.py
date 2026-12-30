"""Intermediario pasivo: retransmite una conexión y muestra lo que ve.

Uso: python espia.py PUERTO_DE_ESCUCHA PUERTO_DE_DESTINO   (siempre en este equipo)
"""

import re
import socket
import sys
import threading


def readable(data: bytes) -> str:
    """Los fragmentos de texto de 6 o más caracteres, como haría un curioso."""
    return " | ".join(match.decode() for match in re.findall(rb"[ -~]{6,}", data))


def forward(source: socket.socket, target: socket.socket, label: str) -> None:
    while data := source.recv(65536):
        print(f"[{label}] {len(data)} bytes. Texto visible: {readable(data)[:300] or 'nada'}", flush=True)
        target.sendall(data)
    try:
        target.shutdown(socket.SHUT_WR)
    except OSError:
        pass  # El otro lado ya cerró.


if __name__ == "__main__":
    listen, destination = int(sys.argv[1]), int(sys.argv[2])
    with socket.create_server(("127.0.0.1", listen)) as server:
        while True:
            client, _ = server.accept()
            upstream = socket.create_connection(("127.0.0.1", destination))
            threading.Thread(target=forward, args=(client, upstream, "cliente"), daemon=True).start()
            threading.Thread(target=forward, args=(upstream, client, "servidor"), daemon=True).start()
