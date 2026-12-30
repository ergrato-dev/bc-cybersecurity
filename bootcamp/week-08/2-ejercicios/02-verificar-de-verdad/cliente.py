"""Un cliente envía una clave a tres servidores. Solo uno es legítimo.

El cliente acepta a todos. Corrígelo en la función client_context.
"""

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

HOST = "api.example"


def client_context(ca_file: str) -> ssl.SSLContext:
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.check_hostname = False  # "Fallaba y así funcionó"
    context.verify_mode = ssl.CERT_NONE
    # Paso 3: confía solo en ca_file y exige certificado válido.
    # Paso 4: exige también que el nombre coincida.
    # Paso 5: reemplaza todo lo anterior por una sola línea.
    return context


# --- Laboratorio: no lo modifiques ---------------------------------------------------------
def certificate(name: str, issuer: str, public_key, issuer_key, is_ca: bool) -> bytes:
    now = datetime.now(timezone.utc)
    common = [x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, text)]) for text in (name, issuer)]
    usage = x509.KeyUsage(not is_ca, False, False, False, False, is_ca, is_ca, False, False)
    subject_id = x509.SubjectKeyIdentifier.from_public_key(public_key)
    issuer_id = x509.AuthorityKeyIdentifier.from_issuer_public_key(issuer_key.public_key())
    return (
        x509.CertificateBuilder()
        .subject_name(common[0])
        .issuer_name(common[1])
        .public_key(public_key)
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - timedelta(minutes=5))
        .not_valid_after(now + timedelta(days=30))
        .add_extension(x509.BasicConstraints(is_ca, None), critical=True)
        .add_extension(usage, critical=True)
        .add_extension(subject_id, critical=False)
        .add_extension(issuer_id, critical=False)
        .add_extension(x509.SubjectAlternativeName([x509.DNSName(name)]), critical=False)
        .sign(issuer_key, None)
        .public_bytes(Encoding.PEM)
    )


def start_server(folder: Path, label: str, pem: bytes, key: Ed25519PrivateKey) -> int:
    path = folder / f"{label}.pem"
    path.write_bytes(key.private_bytes(Encoding.PEM, PrivateFormat.PKCS8, NoEncryption()) + pem)
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(path)
    listener = socket.create_server(("127.0.0.1", 0))

    def serve() -> None:
        raw, _ = listener.accept()
        try:
            with context.wrap_socket(raw, server_side=True) as connection:
                print(f"   el servidor recibió: {connection.recv(100).decode()}")
                connection.sendall(b"ok")
        except (ssl.SSLError, ConnectionError):
            print("   el servidor no recibió nada")

    thread = threading.Thread(target=serve)
    thread.start()
    servers.append(thread)
    return listener.getsockname()[1]


servers: list[threading.Thread] = []

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temporary:
        folder = Path(temporary)
        ca_key, good, fake, other = (Ed25519PrivateKey.generate() for _ in range(4))
        ca_file = folder / "ca.pem"
        ca_file.write_bytes(certificate("CA interna", "CA interna", ca_key.public_key(), ca_key, True))
        cases = {
            "1. Legítimo": (certificate(HOST, "CA interna", good.public_key(), ca_key, False), good),
            "2. Impostor con certificado propio": (certificate(HOST, HOST, fake.public_key(), fake, False), fake),
            "3. Otro equipo de la organización": (
                certificate("impresora.example", "CA interna", other.public_key(), ca_key, False),
                other,
            ),
        }
        for number, (label, (pem, key)) in enumerate(cases.items()):
            print(label)
            port = start_server(folder, str(number), pem, key)
            try:
                with socket.create_connection(("127.0.0.1", port)) as raw:
                    with client_context(str(ca_file)).wrap_socket(raw, server_hostname=HOST) as connection:
                        connection.sendall(b"clave=canta-lento")
                        connection.recv(10)
            except ssl.SSLCertVerificationError as error:
                print(f"   el cliente se negó: {error.verify_message}")
            servers[-1].join()
