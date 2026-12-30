"""Documentos firmados con certificados. Completa los TODO; no cambies las firmas."""

import hashlib
import json
from base64 import b64decode, b64encode
from datetime import datetime, timedelta

from cryptography import x509
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives.serialization import Encoding
from cryptography.x509.oid import NameOID


class DocumentError(Exception):
    """El documento o su certificado no son confiables."""


def signing_input(data: bytes, name: str, kind: str) -> bytes:
    """Lista: los bytes exactos que se firman. El hash resume el documento."""
    fields = {"kind": kind, "name": name, "sha256": hashlib.sha256(data).hexdigest()}
    return json.dumps(fields, sort_keys=True).encode()


# --- Incremento 1 ----------------------------------------------------------------------
def sign(data: bytes, name: str, kind: str, key: Ed25519PrivateKey) -> dict:
    # TODO 1: devuelve {"name", "kind", "data", "signature"}; los bytes en base64 (texto).
    return {"name": name, "kind": kind, "data": "", "signature": ""}


def verify(package: dict, public_key: Ed25519PublicKey) -> bytes:
    # TODO 2: reconstruye signing_input con los campos del paquete, comprueba la firma
    # y devuelve el documento. Convierte InvalidSignature en DocumentError.
    return b""


# --- Lista: certificados -----------------------------------------------------------------
def common_name(certificate: x509.Certificate) -> str:
    return certificate.subject.get_attributes_for_oid(NameOID.COMMON_NAME)[0].value


def build_certificate(subject, public_key, issuer, issuer_key, now, days, is_ca) -> x509.Certificate:
    """Construye y firma un certificado X.509."""
    names = [x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, text)]) for text in (subject, issuer)]
    return (
        x509.CertificateBuilder()
        .subject_name(names[0])
        .issuer_name(names[1])
        .public_key(public_key)
        .serial_number(x509.random_serial_number())
        .not_valid_before(now)
        .not_valid_after(now + timedelta(days=days))
        .add_extension(x509.BasicConstraints(ca=is_ca, path_length=0 if is_ca else None), critical=True)
        .sign(issuer_key, None)
    )


def create_ca(name: str, now: datetime) -> tuple[Ed25519PrivateKey, x509.Certificate]:
    """La institución: se firma a sí misma."""
    key = Ed25519PrivateKey.generate()
    return key, build_certificate(name, key.public_key(), name, key, now, 3650, True)


# --- Incremento 2 ----------------------------------------------------------------------
def issue(ca_key, ca_cert, signer: str, public_key: Ed25519PublicKey, now: datetime, days: int = 90):
    # TODO 3: usa build_certificate. El emisor es common_name(ca_cert) y is_ca es False.
    return None


def check_certificate(certificate, ca_cert, now: datetime, revoked: set[int]) -> None:
    """No devuelve nada: lanza DocumentError si hay un problema."""
    # TODO 4: certificate.verify_directly_issued_by(ca_cert) lanza ValueError, TypeError
    # o InvalidSignature si no lo emitió esa CA.
    # TODO 5: compara now con not_valid_before_utc y not_valid_after_utc.
    # TODO 6: rechaza si certificate.serial_number está en revoked.


def sign_with_certificate(data: bytes, name: str, kind: str, key, certificate) -> dict:
    """Lista: agrega el certificado al paquete. Es público, puede viajar a la vista."""
    return sign(data, name, kind, key) | {"certificate": certificate.public_bytes(Encoding.PEM).decode()}


def verify_with_ca(package: dict, ca_cert, now: datetime, revoked: set[int]) -> tuple[str, bytes]:
    certificate = x509.load_pem_x509_certificate(package["certificate"].encode())
    # TODO 7: comprueba el certificado; luego el documento con certificate.public_key().
    # Devuelve (nombre del firmante, documento).
    return "", b""
