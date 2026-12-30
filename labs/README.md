# 🧪 Entorno de prácticas

Una terminal en Docker con todo lo que piden las prácticas: Python 3.14, `openssl`, `gpg`, `john`, `cryptsetup`, `ssh` y `nft`. Así todos trabajan con las mismas versiones y nada se instala en tu equipo.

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

Si ya tenías la imagen de una semana anterior, reconstrúyela cuando este archivo o el `Dockerfile` cambien:

```bash
docker compose -f labs/compose.yaml build
```

## Laboratorio de red (semana 07)

Un servidor con servicios falsos y dos redes separadas, `oficina` e `invitados`, sin salida a internet:

```bash
docker compose -f labs/red.compose.yaml up -d servidor
docker compose -f labs/red.compose.yaml run --rm oficina
docker compose -f labs/red.compose.yaml run --rm invitado
docker compose -f labs/red.compose.yaml down
```

El servidor tiene la capacidad `NET_ADMIN` para usar `nftables`. Solo alcanza la red de ese contenedor, no la de tu equipo.

## Laboratorio web (semanas 09, 10, 13 y 16)

Una terminal con Flask y una base PostgreSQL. Las aplicaciones son vulnerables a propósito:

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
docker compose -f labs/web.compose.yaml down --volumes
```

La segunda orden borra la base. Las aplicaciones se abren en <http://localhost:5000>.

## Problemas frecuentes

| Síntoma | Causa | Solución |
| --- | --- | --- |
| `Permission denied` al guardar | Tu usuario de Linux no es el 1000 | Ejecuta antes `export LAB_UID=$(id -u) LAB_GID=$(id -g)` y reconstruye la imagen |
| `Cannot connect to the Docker daemon` | Docker no está en marcha | Abre Docker Desktop o inicia el servicio |
| `port is already allocated` | Otro programa usa el puerto 5000 o 5001 | Cierra la otra terminal del laboratorio o ese programa |
| La imagen no refleja un cambio | Se reutiliza la imagen anterior | `docker compose -f labs/compose.yaml build` |

## Decisiones de seguridad

- **Versiones exactas** en la imagen base, en `uv` y en las dependencias de Python, con `uv.lock`.
- **Usuario sin privilegios** y sin capacidades del kernel.
- **Solo se comparte `bootcamp/`**, no tu carpeta personal.

- **Puertos solo en `127.0.0.1`**: nadie más en tu red llega a las aplicaciones vulnerables.
- **Imagen analizada con Trivy** el 2026-12-30. Quedan fallas de paquetes de Debian sin parche publicado, entre ellas una crítica de OpenSSH. Por eso estos contenedores no se exponen ni se usan en producción.
