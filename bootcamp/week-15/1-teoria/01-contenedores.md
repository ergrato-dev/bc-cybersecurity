# 📦 Contenedores

## 🎯 Objetivos

- Explicar qué aísla un contenedor y qué no.
- Reconocer las opciones que anulan el aislamiento.
- Reducir lo que puede hacer un contenedor comprometido.

## 1. No es una máquina virtual

Una máquina virtual tiene su propio sistema operativo. Un contenedor es un **proceso del servidor** al que se le muestra un mundo recortado. Todos comparten el **mismo núcleo**.

![Contenedor y máquina virtual](../0-assets/01-aislamiento.svg)

Linux lo logra con tres piezas:

| Pieza | Qué limita |
| --- | --- |
| **Espacios de nombres** (*namespaces*) | Lo que **ve**: procesos, red, archivos, usuarios |
| **Grupos de control** (*cgroups*) | Lo que **gasta**: memoria, CPU, procesos |
| **Capacidades** y seccomp | Lo que **puede pedir** al núcleo |

Una falla del núcleo o del motor afecta a todos. En enero de 2024, CVE-2024-21626 permitía salir de un contenedor hacia el servidor por un descriptor de archivo que `runc` dejaba abierto. Mantener actualizado el motor es parte de la seguridad de tus aplicaciones.

## 2. Opciones que abren la puerta

| Opción | Consecuencia |
| --- | --- |
| `--privileged` | Casi todos los permisos del servidor |
| Montar `/var/run/docker.sock` | Quien controle el contenedor **controla Docker**, y con él, el servidor |
| Montar `/` o `/etc` | Lee y cambia archivos del servidor |
| `--network host` | Sin aislamiento de red |
| `-p 5432:5432` | Publica en **todas** las interfaces, y Docker puede saltarse las reglas de tu firewall |

Este último es frecuente. Usa `127.0.0.1:5432:5432`, o no publiques: los servicios de un mismo Compose se comunican sin abrir puertos. Así lo hace el laboratorio web.

### Caso: Tesla, 2018

Un panel de administración de Kubernetes estaba en internet sin contraseña. Dentro había credenciales de la nube. Los atacantes las usaron para minar criptomonedas, con un consumo bajo para no llamar la atención. No hubo falla de software: configuración.

## 3. Mínimo privilegio

Por defecto, el proceso corre como **root** dentro del contenedor. Es el mismo usuario 0 del servidor, con menos capacidades. Si algo falla en el aislamiento, la diferencia entre root y un usuario común es enorme.

```yaml
services:
  api:
    image: ejemplo/api:1.4.2
    user: "10001:10001"
    read_only: true
    tmpfs: [/tmp]
    cap_drop: [ALL]
    security_opt: ["no-new-privileges:true"]
    mem_limit: 256m
    pids_limit: 100
```

Cada línea quita una herramienta al atacante. Con el sistema de archivos de solo lectura no instala nada; sin límite de procesos, uno solo puede agotar el servidor.

## 4. La imagen

- **Base pequeña**, con versión exacta. Nunca `latest`: no sabes qué ejecutas ni puedes repetirlo. Lo más estricto es fijar el **resumen** (`@sha256:…`).
- **Varias etapas**: se compila en una y se copia solo el resultado. El compilador no viaja a producción.
- **Escaneo** en cada construcción y periódicamente después (semana 12): la imagen no cambia, las fallas conocidas sí.
- **Nada de secretos.** Cada instrucción crea una **capa** permanente. Copiar una clave y borrarla en la línea siguiente la deja en la capa anterior. Lo comprobarás.

## 5. Orquestadores

Kubernetes administra muchos contenedores. Agrega sus propios riesgos: un panel expuesto, permisos amplios para las cuentas de servicio, red interna abierta por defecto entre todos los servicios y secretos que solo están codificados en Base64 (semana 04) si no se configura el cifrado.

## ✅ Comprueba que lo entendiste

1. ¿Por qué montar `docker.sock` equivale a dar root del servidor?
2. ¿Qué gana un atacante si el contenedor puede escribir en su disco?
3. ¿Por qué un escaneo limpio de hace seis meses ya no dice mucho?

[← Semana](../README.md) · [Siguiente: Nube →](02-nube.md)
