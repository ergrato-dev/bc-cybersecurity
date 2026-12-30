"""Derechos de los titulares y publicación segura de datos. Completa los TODO."""

import hashlib
import hmac
import os
from datetime import date
from pathlib import Path

import psycopg
from psycopg.rows import dict_row

URL = os.environ["DATABASE_URL"]
FOLDER = Path(__file__).parent


def connect() -> psycopg.Connection:
    """Úsala con with: al salir confirma todo; si hay un error, deshace todo."""
    return psycopg.connect(URL, row_factory=dict_row)


def reset_db() -> None:
    with connect() as connection:
        connection.execute((FOLDER / "esquema.sql").read_text())
        connection.execute((FOLDER / "datos.sql").read_text())


def authorize(holder_id: int, purpose: str, text_version: str) -> None:
    """Registra una autorización. Si ya hay una vigente para esa finalidad, no la repite."""
    # TODO 1: INSERT en autorizaciones. El índice único de esquema.sql permite usar
    # ON CONFLICT DO NOTHING.


def revoke(holder_id: int, purpose: str) -> None:
    """Marca la autorización vigente como revocada. No borra la fila."""
    # TODO 2: UPDATE … SET revocada = now(), solo si revocada IS NULL.


def recipients(purpose: str) -> list[str]:
    """Correos de quienes tienen autorización vigente para esa finalidad, en orden alfabético."""
    # TODO 3: JOIN de titulares y autorizaciones.
    return []


def export(holder_id: int) -> dict:
    """{"titular": {…}, "autorizaciones": [{…}], "compras": [{…}]}. LookupError si no existe."""
    # TODO 4: incluye las autorizaciones revocadas: también son datos de la persona.
    return {}


def erase(holder_id: int) -> None:
    """Suprime a la persona y desvincula sus compras. LookupError si no existe."""
    # TODO 5: en una sola conexión: compras (titular_id = NULL), autorizaciones, titulares.
    # El orden importa por las llaves foráneas.


def purge(before: date) -> int:
    """Elimina las compras anteriores a la fecha y devuelve cuántas eran."""
    # TODO 6: cursor.rowcount dice cuántas filas cambió la última instrucción.
    return 0


def pseudonym(value: str, key: bytes) -> str:
    """HMAC-SHA256 en hexadecimal, sin distinguir mayúsculas ni espacios en los extremos."""
    # TODO 7
    return value


def statistics(k: int = 5) -> list[dict]:
    """[{"municipio", "decada", "personas"}], sin los grupos de menos de k personas."""
    # TODO 8: decada es un entero, como 1990. En PostgreSQL:
    # (extract(year FROM nacimiento)::int / 10) * 10. Filtra los grupos con HAVING.
    return []


if __name__ == "__main__":
    reset_db()
    print(export(1))
    print(statistics())
