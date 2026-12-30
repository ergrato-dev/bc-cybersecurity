"""Servidores TLS locales para las pruebas. No lo modifiques."""

import socket
import ssl
import tempfile
import threading
from datetime import datetime, timedelta, timezone
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, NoEncryption, PrivateFormat
from cryptography.x509.oid import NameOID


class Lab:
    """Una CA propia y servidores que atienden una conexión."""

    def __init__(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.folder = Path(self.temporary.name)
        self.ca_key = Ed25519PrivateKey.generate()
        self.ca_file = str(self.folder / "ca.pem")
        Path(self.ca_file).write_bytes(self.certificate("CA de prueba", self.ca_key.public_key(), 3650, True))
        self.requests: list[bytes] = []
        self.threads: list[threading.Thread] = []

    def close(self) -> None:
        for thread in self.threads:
            thread.join(timeout=5)
        self.temporary.cleanup()

    def certificate(self, name: str, public_key, days: int, is_ca: bool = False) -> bytes:
        now = datetime.now(timezone.utc)
        usage = x509.KeyUsage(not is_ca, False, False, False, False, is_ca, is_ca, False, False)
        names = [x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, t)]) for t in (name, "CA de prueba")]
        return (
            x509.CertificateBuilder()
            .subject_name(names[0])
            .issuer_name(names[1])
            .public_key(public_key)
            .serial_number(x509.random_serial_number())
            .not_valid_before(now - timedelta(days=100))
            .not_valid_after(now + timedelta(days=days, hours=1))
            .add_extension(x509.BasicConstraints(is_ca, None), critical=True)
            .add_extension(usage, critical=True)
            .add_extension(x509.SubjectKeyIdentifier.from_public_key(public_key), critical=False)
            .add_extension(
                x509.AuthorityKeyIdentifier.from_issuer_public_key(self.ca_key.public_key()), critical=False
            )
            .add_extension(x509.SubjectAlternativeName([x509.DNSName(name)]), critical=False)
            .sign(self.ca_key, None)
            .public_bytes(Encoding.PEM)
        )

    def serve(self, name: str = "sitio.example", days: int = 60, headers: str = "") -> int:
        """Inicia un servidor y devuelve su puerto."""
        key = Ed25519PrivateKey.generate()
        path = self.folder / f"{len(self.threads)}.pem"
        private = key.private_bytes(Encoding.PEM, PrivateFormat.PKCS8, NoEncryption())
        path.write_bytes(private + self.certificate(name, key.public_key(), days))
        context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        context.load_cert_chain(path)
        listener = socket.create_server(("127.0.0.1", 0))
        listener.settimeout(5)

        def run() -> None:
            with listener:
                try:
                    raw, _ = listener.accept()
                    with context.wrap_socket(raw, server_side=True) as connection:
                        self.requests.append(connection.recv(4096))
                        connection.sendall(f"HTTP/1.1 200 OK\r\n{headers}\r\n".encode())
                except OSError:
                    pass  # El cliente se negó o nunca se conectó.

        thread = threading.Thread(target=run)
        thread.start()
        self.threads.append(thread)
        return listener.getsockname()[1]
