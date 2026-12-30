"""Núcleo de inicio de sesión. Completa los TODO; no cambies las firmas."""

import hashlib
import hmac
import secrets
import struct
import time
from pathlib import Path

STEP = 30
GENERIC_ERROR = "Datos de acceso incorrectos"


# --- Listo: se estudia en la semana 04 -------------------------------------------------
def hash_password(password: str) -> bytes:
    salt = secrets.token_bytes(16)
    return salt + hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)


def check_hash(password: str, stored: bytes) -> bool:
    salt, expected = stored[:16], stored[16:]
    actual = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return hmac.compare_digest(actual, expected)


def hotp(secret: bytes, counter: int) -> str:
    mac = hmac.new(secret, struct.pack(">Q", counter), hashlib.sha1).digest()
    offset = mac[-1] & 0x0F
    number = struct.unpack(">I", mac[offset : offset + 4])[0] & 0x7FFFFFFF
    return str(number % 1_000_000).zfill(6)


def load_blocklist(path: str = "blocklist.txt") -> set[str]:
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return {line.strip().lower() for line in lines if line.strip() and not line.startswith("#")}


# --- Incremento 1 ----------------------------------------------------------------------
def password_problems(password: str, username: str, blocklist: set[str], mfa: bool) -> list[str]:
    """Lista de problemas; vacía si la clave es aceptable."""
    problems: list[str] = []
    # TODO 1: longitud mínima, 15 u 8 si hay MFA. Mensaje: "corta"
    # TODO 2: está en la lista de bloqueo, sin importar mayúsculas. Mensaje: "común"
    # TODO 3: contiene el nombre de usuario, sin importar mayúsculas. Mensaje: "contiene usuario"
    return problems


class Throttle:
    """Retraso creciente por cuenta: 3 fallos gratis y luego 2, 4, 8... hasta 300 s."""

    FREE, MAXIMUM = 3, 300

    def __init__(self) -> None:
        self._failures: dict[str, int] = {}
        self._blocked_until: dict[str, float] = {}

    def wait_seconds(self, account: str, now: float) -> float:
        return max(0.0, self._blocked_until.get(account, 0.0) - now)

    def failure(self, account: str, now: float) -> None:
        # TODO 4: suma un fallo. Desde el cuarto, calcula la espera y guarda hasta cuándo.
        pass

    def success(self, account: str) -> None:
        # TODO 5: olvida los fallos y la espera de la cuenta.
        pass


# --- Incremento 2 ----------------------------------------------------------------------
class TotpVerifier:
    """Verifica códigos y recuerda el último intervalo usado."""

    def __init__(self, secret: bytes) -> None:
        self._secret = secret
        self._last_counter = -1

    def verify(self, code: str, now: float) -> bool:
        # TODO 6: prueba el intervalo anterior, el actual y el siguiente.
        # Ignora los que no sean mayores que _last_counter. Si acierta, actualízalo.
        return False


class AuthService:
    def __init__(self) -> None:
        self._users: dict[str, tuple[bytes, TotpVerifier]] = {}
        self._throttle = Throttle()
        self._dummy_hash = hash_password(secrets.token_urlsafe(16))

    def register(self, username: str, password: str, secret: bytes) -> None:
        self._users[username] = (hash_password(password), TotpVerifier(secret))

    def login(self, username: str, password: str, code: str, now: float | None = None) -> str:
        """Devuelve "OK", GENERIC_ERROR o "Espera N s"."""
        now = time.time() if now is None else now
        # TODO 7: si hay espera pendiente, devuélvela redondeada hacia arriba.
        # TODO 8: comprueba la clave. Si el usuario no existe, usa _dummy_hash.
        # TODO 9: solo si la clave es correcta, comprueba el código.
        # TODO 10: registra el éxito o el fallo en _throttle y devuelve el resultado.
        return GENERIC_ERROR
