"""Crea acceso.log: un día de un sitio inventado, con actividad normal y tres sospechosos."""

import random
from datetime import UTC, datetime, timedelta
from pathlib import Path

START = datetime(2026, 11, 20, tzinfo=UTC)
PAGES = ["/", "/productos", "/productos/12", "/contacto", "/estilos.css", "/carrito"]
PROBES = ["/.env", "/.git/config", "/wp-login.php", "/admin", "/backup.zip", "/phpmyadmin/", "/config.old"]


def line(second: int, ip: str, method: str, path: str, status: int, agent: str) -> tuple[int, str]:
    moment = (START + timedelta(seconds=second)).strftime("%d/%b/%Y:%H:%M:%S +0000")
    return second, f'{ip} - - [{moment}] "{method} {path} HTTP/1.1" {status} {random.randrange(200, 9000)} "-" "{agent}"'


if __name__ == "__main__":
    random.seed(14)
    lines = []
    for _ in range(4000):  # Visitantes.
        path = random.choice(PAGES)
        lines.append(line(random.randrange(86_400), f"192.0.2.{random.randrange(1, 200)}", "GET", path, 200, "Firefox"))
    for _ in range(60):  # Enlaces rotos: errores 404 sin mala intención.
        lines.append(line(random.randrange(86_400), f"192.0.2.{random.randrange(1, 200)}", "GET", "/promo-2024", 404, "Chrome"))
    for number in range(160):  # Alguien busca archivos olvidados.
        lines.append(line(11_000 + number * 2, "203.0.113.77", "GET", random.choice(PROBES), 404, "curl/8.5"))
    lines.append(line(11_330, "203.0.113.77", "GET", "/backup.zip", 200, "curl/8.5"))
    for number in range(90):  # Alguien prueba contraseñas.
        lines.append(line(50_000 + number * 3, "198.51.100.23", "POST", "/login", 401, "python-requests"))
    lines.append(line(50_271, "198.51.100.23", "POST", "/login", 302, "python-requests"))
    for number in range(288):  # El monitor propio, cada 5 minutos.
        lines.append(line(number * 300, "192.0.2.250", "GET", "/salud", 404 if number < 40 else 200, "monitor-interno"))
    for number in range(12):  # Una persona olvidó su clave.
        lines.append(line(61_000 + number * 40, "192.0.2.33", "POST", "/login", 401 if number < 11 else 302, "Firefox"))
    Path("acceso.log").write_text("\n".join(text for _, text in sorted(lines)) + "\n")
    print(len(lines), "líneas en acceso.log")
