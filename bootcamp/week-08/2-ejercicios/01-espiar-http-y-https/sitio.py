"""Sitio de práctica: HTTP en el puerto 8000 y HTTPS en el 8443."""

import ssl
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Site(BaseHTTPRequestHandler):
    def do_POST(self) -> None:
        self.rfile.read(int(self.headers["Content-Length"]))
        body = b"Bienvenida, Ana. Saldo: 81000\n"
        self.send_response(200)
        self.send_header("Set-Cookie", "sesion=secreta-81")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args) -> None:
        pass


if __name__ == "__main__":
    plain = ThreadingHTTPServer(("127.0.0.1", 8000), Site)
    secure = ThreadingHTTPServer(("127.0.0.1", 8443), Site)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain("/tmp/sitio/sitio.crt", "/tmp/sitio/sitio.key")
    secure.socket = context.wrap_socket(secure.socket, server_side=True)
    threading.Thread(target=plain.serve_forever, daemon=True).start()
    secure.serve_forever()
