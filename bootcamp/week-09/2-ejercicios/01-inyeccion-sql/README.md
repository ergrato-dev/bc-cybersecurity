# 💉 Ejercicio 01: Inyección SQL

**Tiempo**: 90 minutos · **Archivos**: `tienda.py`, `esquema.sql`

Atacas una tienda de práctica y la corriges. Verás en la terminal cada consulta que llega a la base.

> ⚖️ Prueba estas entradas **solo aquí**. Escribirlas en un formulario ajeno, aunque sea «para ver», es acceso abusivo a un sistema informático (Ley 1273 de 2009).

Desde la raíz del repositorio:

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-09/2-ejercicios/01-inyeccion-sql
python tienda.py
```

Abre <http://localhost:5000> en tu navegador. Deja la terminal a la vista.

## Paso 1: Rompe la consulta

Busca `café` y mira el SQL. Luego busca `D'Angelo`.

**Responde**: una clienta real encontraría este error sin mala intención. ¿Qué le dice a un atacante?

## Paso 2: Muestra lo oculto

Hay un producto sin publicar. Antes de escribir algo, copia la consulta de la terminal en papel y piensa qué texto anula `publicado AND`. Después prueba:

```text
%' OR true --
```

**Responde**: escribe la consulta completa que se ejecutó y marca qué parte quedó como comentario.

## Paso 3: Entra sin clave

En el formulario de inicio usa como usuario `admin' --` y cualquier clave.

**Responde**: la clave se guarda como hash. ¿Por qué no sirvió de nada?

## Paso 4: Lee otra tabla

Busca:

```text
' UNION SELECT nombre || ' ' || clave_sha256, 0 FROM usuarios --
```

Copia el hash de `admin`. Con lo aprendido en la semana 04, recupera la clave con un diccionario de cinco palabras y entra con ella.

**Responde**: nombra tres fallas distintas que se encadenaron.

## Paso 5: Parámetros

Corrige las dos consultas. En la búsqueda, los comodines van en el **valor**, no en la consulta:

```python
rows = query("… nombre ILIKE %s ORDER BY …", (f"%{text}%",))
```

Reinicia (Ctrl+C) y repite los pasos 1 a 4. `D'Angelo` debe funcionar y los ataques no.

## Paso 6: Lo que quedó

Corregiste `text` pero `orden` sigue pegado a la consulta. Compruébalo en la barra de direcciones:

```text
http://localhost:5000/buscar?orden=(SELECT 1/(SELECT count(*) FROM usuarios WHERE nombre='nadie'))
http://localhost:5000/buscar?orden=(SELECT 1/(SELECT count(*) FROM usuarios WHERE nombre='admin'))
```

La primera da error y la segunda no.

**Responde**: aunque no se vea ningún dato, ¿qué pregunta acabas de responder con «sí» o «no»? ¿Cómo leerías así una clave, letra por letra?

Corrige con una lista cerrada que solo acepte `nombre` y `precio`.

## Paso 7: El mensaje de error

Cambia `database_error`: el visitante recibe «Ocurrió un error» y el detalle va al registro con `app.logger.error`.

## Paso 8: Mínimo privilegio

En **otra terminal**, desde la raíz del repositorio, crea un usuario que solo pueda leer productos:

```bash
docker compose -f labs/web.compose.yaml exec db psql -U postgres -c "
CREATE ROLE catalogo LOGIN PASSWORD 'solo-laboratorio';
GRANT SELECT ON productos TO catalogo;"
docker compose -f labs/web.compose.yaml exec -e PGPASSWORD=solo-laboratorio db \
  psql -h 127.0.0.1 -U catalogo postgres -c "SELECT * FROM usuarios"
```

**Responde**: si la búsqueda usara este usuario y tuviera la falla del paso 4, ¿qué pasaría? ¿Reemplaza a los parámetros?

Al terminar, borra el laboratorio:

```bash
docker compose -f labs/web.compose.yaml down --volumes
```

## ✅ Al terminar

- [ ] Los ataques de los pasos 2, 3, 4 y 6 ya no funcionan
- [ ] La búsqueda de `D'Angelo` funciona
- [ ] Explico qué aporta cada corrección

[← Teoría](../../1-teoria/04-encontrar-fallas.md) · [Siguiente: XSS →](../02-xss/README.md)
