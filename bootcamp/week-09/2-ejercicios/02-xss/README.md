# 📜 Ejercicio 02: XSS

**Tiempo**: 60 minutos · **Archivos**: `foro.py`, `saludo.js`

Un foro tiene los tres tipos de XSS. Los provocas, los corriges y agregas una segunda capa.

```bash
docker compose -f labs/web.compose.yaml run --rm --service-ports web
cd week-09/2-ejercicios/02-xss
python foro.py
```

Abre <http://localhost:5000>. Ten a la vista la terminal y la consola del navegador (F12).

## Paso 1: Almacenado

Publica cada comentario y observa:

```html
<b>negrita</b>
<img src=x onerror="document.title='ejecutado'">
```

**Responde**: no hay ninguna etiqueta `script`. ¿Por qué se ejecutó? ¿Qué demuestra sobre filtrar la palabra «script»?

## Paso 2: El daño

```html
<img src=x onerror="fetch('/robo?dato='+encodeURIComponent(document.cookie))">
```

Mira la terminal y recarga la página.

**Responde**: ¿quién más enviará su cookie? ¿Qué hace el atacante con ella?

## Paso 3: Reflejado

Abre esta dirección:

```text
http://localhost:5000/buscar?q=<img src=x onerror="document.title='reflejado'">
```

**Responde**: ¿cómo haría el atacante para que otra persona la abra? Relaciónalo con la semana 03.

Corrige las dos fallas del servidor: quita `|safe` y usa `render_template_string` con `{{ q }}` en la búsqueda. Reinicia y repite.

## Paso 4: Basado en DOM

```text
http://localhost:5000/#<img src=x onerror="document.title='dom'">
```

Sigue funcionando.

**Responde**: busca en la terminal lo que va después de `#`. ¿Por qué no aparece? ¿Qué implica para detectar el ataque?

Corrige `saludo.js` con `textContent`. Recarga sin caché: Ctrl+Shift+R.

## Paso 5: Limita lo que se puede robar

Agrega `httponly=True` y `samesite="Lax"` a la cookie. En la consola escribe `document.cookie`.

**Responde**: ¿por qué no se agrega `secure=True` en este laboratorio y sí en producción?

## Paso 6: Segunda capa

Para ver qué aporta CSP, **vuelve a poner `|safe`** y agrega:

```python
@app.after_request
def security_headers(response):
    response.headers["Content-Security-Policy"] = "default-src 'self'; object-src 'none'; base-uri 'none'"
    return response
```

Repite el paso 1 y mira la consola.

**Responde**: la negrita se sigue viendo y el código no se ejecuta. ¿Qué daño podría hacer todavía un atacante que inserta HTML sin JavaScript? Piensa en un formulario.

**Quita `|safe` otra vez.**

## ✅ Al terminar

- [ ] Los tres tipos están corregidos en su origen
- [ ] La cookie no se lee desde JavaScript
- [ ] CSP bloquea código insertado
- [ ] Un comentario como `3 < 5` se ve bien

[← Inyección SQL](../01-inyeccion-sql/README.md) · [Siguiente: CSRF →](../03-csrf/README.md)
