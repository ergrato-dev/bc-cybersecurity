# 🗝️ Secretos

## 🎯 Objetivos

- Elegir dónde guardar una credencial.
- Actuar cuando se publica una.
- Reducir la cantidad de secretos que existen.

## 1. Dónde terminan

Contraseñas de bases, claves de API, tokens, llaves privadas. Cada año se detectan **decenas de millones** en repositorios públicos de GitHub. Hay programas que revisan cada publicación, y una clave de nube expuesta suele probarse en **minutos**.

Borrarla en el siguiente commit no sirve: Git guarda la historia, y alguien ya pudo clonar.

![Dónde vive un secreto](../0-assets/03-secretos.svg)

| Lugar | Valoración |
| --- | --- |
| En el código | Nunca |
| Archivo `.env` fuera de Git | Solo desarrollo local |
| Variable de entorno | Aceptable; aparece en `docker inspect`, volcados y procesos hijos |
| Archivo montado (secretos de Compose o Kubernetes) | Mejor: solo lo lee quien lo necesita |
| **Gestor de secretos** | Lo mejor para producción: cifrado, permisos, registro de uso y rotación |
| **Sin secreto**: identidad de la máquina | Ideal cuando la plataforma lo permite |

## 2. Se publicó una clave

El orden importa:

1. **Revócala** o reemplázala. Ahora, antes de limpiar nada.
2. **Revisa los registros** de uso desde que se publicó.
3. Busca **qué creó** quien la usó: cuentas, máquinas, otras claves.
4. Quítala del código y, si vale la pena, de la historia.
5. Pregunta **por qué fue posible** y cierra esa causa (semana 14).

El error habitual es empezar por el paso 4 y darse por satisfecho.

## 3. Que no ocurra

- Un **analizador** antes del commit y otro en CI. Gitleaks y la protección de GitHub reconocen formatos conocidos.
- `.gitignore` y `.dockerignore` desde el primer día. `COPY . .` mete el `.env` en la imagen.
- Un `.env.example` con los **nombres** y sin valores.
- Secretos **distintos** por ambiente y por servicio. Si uno se filtra, el daño queda contenido.
- **Vencimiento corto** y rotación automática. Rotar a mano se olvida.

Al construir una imagen que necesita una clave, usa el montaje de secretos, que no deja rastro en las capas:

```dockerfile
RUN --mount=type=secret,id=token comando-que-lo-necesita
```

## 4. Sin secreto que robar

Un proceso de CI que publica en la nube solía guardar una clave permanente. Hoy puede presentar una **identidad firmada y temporal** (OIDC): la nube comprueba que la petición viene de ese repositorio y esa rama, y entrega un permiso de minutos. No hay nada que rotar ni que filtrar.

Es la misma idea de las passkeys (semana 02): demostrar quién eres sin enviar algo que se pueda copiar.

## ✅ Comprueba que lo entendiste

1. Subiste una clave y borraste el commit a los dos minutos. ¿Qué haces?
2. ¿Qué ventaja tiene un archivo montado sobre una variable de entorno?
3. ¿Cuántos secretos usa el sistema de tu dominio? ¿Cuál podrías eliminar?

[← Nube](02-nube.md) · [Siguiente: Aplicaciones con LLM →](04-llm.md)
