# 📜 Cross-site scripting (XSS)

## 🎯 Objetivos

- Distinguir XSS reflejado, almacenado y basado en DOM.
- Codificar la salida según el contexto.
- Usar CSP y `HttpOnly` como segunda capa.

## 1. Tu sitio ejecuta el código de otro

Un comentario se guarda como `<script>…</script>` y la página lo muestra tal cual. El navegador de **cada visitante** lo ejecuta con la confianza de tu sitio.

La **política de mismo origen** impide que `malo.example` lea datos de `banco.example`. XSS la salta: el código malicioso ya corre **dentro** de `banco.example`.

Ese código puede hacer todo lo que hace la persona: leer lo que ve, enviar formularios en su nombre, mostrar un inicio de sesión falso o robar la cookie, si está a su alcance.

![Tres caminos hasta el navegador](../0-assets/02-xss.svg)

| Tipo | Dónde vive el código | Llega a |
| --- | --- | --- |
| Reflejado | En la URL; el servidor lo repite en la respuesta | Quien abra el enlace |
| Almacenado | En la base de datos | Todos los que vean la página |
| Basado en DOM | En la URL; lo inserta el propio JavaScript | Quien abra el enlace |

El último **no pasa por el servidor**, así que no aparece en sus registros ni lo corrige una plantilla.

### Caso: Samy, 2005

Un usuario de MySpace guardó en su perfil un código que hacía dos cosas a quien lo visitaba: agregarlo como amigo y copiarse en su perfil. En menos de un día alcanzó más de un millón de cuentas y la red tuvo que cerrar para limpiarse. Era una broma. Mostró lo que un XSS almacenado puede hacer.

## 2. La solución: codificar al mostrar

El dato se guarda como llegó y se **codifica al escribirlo en la página**, según dónde va:

```text
<script>  →  &lt;script&gt;     (se ve, no se ejecuta)
```

| Contexto | Cómo |
| --- | --- |
| Texto HTML | Codificación HTML: la hace la plantilla |
| Atributo | Igual, y **siempre entre comillas** |
| URL en `href` | Codificar y exigir `https:`; `javascript:…` también es una URL |
| Dentro de `<script>` | Evítalo. Si no, como JSON con `\|tojson` |

Las plantillas modernas (Jinja2 en Flask, React, Vue, Angular) codifican solas. El problema aparece cuando alguien **desactiva** esa protección:

| Tecnología | Señal de alarma |
| --- | --- |
| Jinja2 | `\|safe`, `Markup()`, HTML armado con f-strings |
| React | `dangerouslySetInnerHTML` |
| Vue | `v-html` |
| JavaScript | `innerHTML`, `document.write` |

En JavaScript, usa `textContent` para insertar texto.

Si **necesitas** aceptar HTML, como en un editor de texto con formato, pásalo por un sanitizador mantenido, como DOMPurify. No escribas uno propio.

## 3. Segunda capa

**CSP** (*Content Security Policy*) le dice al navegador qué puede ejecutar:

```text
Content-Security-Policy: default-src 'self'; object-src 'none'; base-uri 'none'
```

Con `default-src 'self'` solo corren scripts que vienen de archivos de tu sitio. Un `<script>` insertado en un comentario **no se ejecuta**. Exige que tu propio JavaScript esté en archivos aparte, o que lleve un valor único por respuesta (*nonce*).

```text
Set-Cookie: sesion=…; HttpOnly; Secure; SameSite=Lax
```

**`HttpOnly`** impide que JavaScript lea la cookie. No detiene un XSS: el código aún puede actuar **desde** el navegador de la víctima. Reduce lo que se puede robar.

Son capas de respaldo. La solución sigue siendo codificar.

## 4. Validar no es codificar

| | Validar la entrada | Codificar la salida |
| --- | --- | --- |
| Pregunta | ¿Este dato tiene sentido aquí? | ¿Cómo lo escribo sin que se interprete? |
| Ejemplo | La edad es un número de 0 a 120 | `<` se vuelve `&lt;` |
| Evita | Datos incorrectos, abusos | Inyección |

Se hacen ambas. `O'Brien <3` es un nombre de usuario **válido** que rompe una página si no se codifica.

## ✅ Comprueba que lo entendiste

1. ¿Por qué el almacenado suele ser más grave que el reflejado?
2. Un compañero codifica los comentarios antes de guardarlos. ¿Qué problemas trae?
3. `HttpOnly` está activo. ¿Qué puede hacer todavía un XSS?

[← Inyección SQL](01-inyeccion-sql.md) · [Siguiente: CSRF y sesiones →](03-csrf-y-sesiones.md)
