"""Servicios falsos para practicar con el firewall: cada puerto responde su nombre."""

import socketserver
import threading

PORTS = {22: "ssh", 80: "web", 443: "web-segura", 5432: "base-de-datos", 8080: "administracion"}


class Hello(socketserver.BaseRequestHandler):
    def handle(self) -> None:
        self.request.sendall(f"{PORTS[self.server.server_address[1]]}\n".encode())


if __name__ == "__main__":
    for port in PORTS:
        server = socketserver.ThreadingTCPServer(("0.0.0.0", port), Hello)
        threading.Thread(target=server.serve_forever).start()
