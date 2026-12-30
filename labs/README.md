# 🧪 Entorno de prácticas

Una terminal en Docker con todo lo que piden las prácticas: Python 3.14, `openssl`, `gpg`, `john` y `cryptsetup`. Así todos trabajan con las mismas versiones y nada se instala en tu equipo.

## Requisitos

- Docker con Docker Compose. En Windows, Docker Desktop con WSL2.
- Conexión a internet la primera vez, para construir la imagen.

## Uso

Desde la raíz del repositorio:

```bash
docker compose -f labs/compose.yaml run --rm lab
```

La primera vez construye la imagen. Después quedas dentro del contenedor, en `/work`, que es la carpeta `bootcamp/` de tu copia del repositorio. Lo que edites con tu editor se ve dentro del contenedor, y al revés.

```bash
python --version
cd week-02/2-ejercicios/01-fuerza-y-filtraciones
exit
```

`exit` cierra y borra el contenedor. Tus archivos se conservan, porque viven en tu disco.

## Problemas frecuentes

| Síntoma | Causa | Solución |
| --- | --- | --- |
| `Permission denied` al guardar | Tu usuario de Linux no es el 1000 | Ejecuta antes `export LAB_UID=$(id -u) LAB_GID=$(id -g)` |
| `Cannot connect to the Docker daemon` | Docker no está en marcha | Abre Docker Desktop o inicia el servicio |
| La imagen no refleja un cambio | Se reutiliza la imagen anterior | `docker compose -f labs/compose.yaml build` |

## Decisiones de seguridad

- **Versiones exactas** en la imagen base, en `uv` y en las dependencias de Python, con `uv.lock`.
- **Usuario sin privilegios** y sin capacidades del kernel.
- **Solo se comparte `bootcamp/`**, no tu carpeta personal.

Las aplicaciones vulnerables (DVWA, Juice Shop) se agregarán en las semanas que las usan.
