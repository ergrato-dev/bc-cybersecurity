# 🎭 CSRF y sesiones

## 🎯 Objetivos

- Explicar cómo un sitio ajeno puede actuar en tu nombre.
- Combinar `SameSite`, tokens y verificación de origen.
- Administrar una sesión de forma segura.

## 1. El navegador es demasiado servicial

Entraste a tu banco y el navegador guarda la cookie de sesión. La adjunta en **cada** petición a ese sitio, sin importar quién la originó.

Visitas otra página, que contiene:

```html
<form action="https://banco.example/transferir" method="post">
  <input name="para" value="mallory"><input name="valor" value="500000">
</form>
<script>document.forms[0].submit()</script>
```

La petición sale de tu navegador, hacia tu banco, con tu cookie. El banco ve a una clienta con sesión válida. Eso es **CSRF**: falsificación de petición entre sitios.

![Una petición con tu cookie y la intención de otro](../0-assets/03-csrf.svg)

El atacante **no ve** la respuesta ni la cookie. No lo necesita: le basta con que la acción ocurra.

| | XSS | CSRF |
| --- | --- | --- |
| Dónde corre el atacante | Dentro de tu sitio | En el suyo |
| Abusa de | La confianza del usuario en el sitio | La confianza del sitio en el navegador |
| Puede leer respuestas | Sí | No |

Un XSS **anula** las defensas contra CSRF: corre dentro del sitio y puede leer el token.

### Caso: routers domésticos en Brasil, 2011-2012

Millones de módems tenían una falla de CSRF en su página de administración. Al visitar un sitio preparado, el navegador de la víctima cambiaba el DNS de su propio router. Después, al escribir la dirección de su banco, llegaba a una copia. Une tres semanas del curso: CSRF, DNS y phishing.

## 2. Las defensas

**1. Los GET no cambian nada.** Si `/borrar?id=5` borra, basta un enlace o una imagen: `<img src="…/borrar?id=5">`. Las acciones van por POST, PUT o DELETE.

**2. Cookies `SameSite`.**

| Valor | La cookie viaja desde otro sitio |
| --- | --- |
| `Strict` | Nunca |
| `Lax` | Solo al seguir un enlace (GET) |
| `None` | Siempre; exige `Secure` |

`Lax` detiene el formulario de arriba. Algunos navegadores lo suponen si no indicas nada, y no todos: **escríbelo**. «Mismo sitio» incluye los subdominios: `blog.banco.example` no cuenta como ajeno.

**3. Token anti-CSRF.** Un valor aleatorio ligado a la sesión, en un campo oculto. El sitio ajeno no puede leerlo, así que no puede enviarlo. La mayoría de los marcos de trabajo lo incluyen: úsalo.

**4. Comprobar el origen.** El navegador envía `Origin` y `Sec-Fetch-Site`, que una página no puede falsificar. Rechazar los POST con `Sec-Fetch-Site: cross-site` es una defensa simple y moderna.

**5. Pedir confirmación** en lo crítico: contraseña o passkey antes de cambiar el correo o transferir.

Una API que se autentica con una cabecera `Authorization` no sufre CSRF: el navegador no la agrega solo. En cambio, si guardas ese token en `localStorage`, un XSS puede leerlo.

## 3. La sesión

HTTP no recuerda nada entre peticiones. La sesión es un identificador que el navegador presenta cada vez, y vale tanto como la contraseña.

- **Impredecible**: 128 bits aleatorios o más. Lo genera el marco de trabajo.
- **Nuevo al iniciar sesión**. Si se conserva el anterior, alguien puede haberlo fijado de antemano: *session fixation*.
- **Con fin**: por inactividad y por tiempo total. Cerrar sesión la elimina **en el servidor**, no solo en el navegador.
- **Con prefijo `__Host-`** en el nombre: el navegador exige `Secure` y que ningún subdominio la haya puesto.

En Flask, la sesión es una cookie **firmada, no cifrada**: el usuario puede leerla y no alterarla. No guardes secretos ahí. Quien obtenga `SECRET_KEY` puede fabricar la sesión de cualquiera.

## ✅ Comprueba que lo entendiste

1. ¿Por qué el atacante no puede copiar el token de tu formulario?
2. Tu sitio usa `SameSite=Lax` y un GET que borra. ¿Estás a salvo?
3. ¿Qué diferencia hay entre borrar la cookie y cerrar la sesión en el servidor?

[← XSS](02-xss.md) · [Siguiente: Encontrar fallas →](04-encontrar-fallas.md)
