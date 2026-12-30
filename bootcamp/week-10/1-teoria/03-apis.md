# 🔌 APIs seguras

## 🎯 Objetivos

- Controlar qué campos salen y cuáles se pueden modificar.
- Limitar el uso sin perjudicar a los usuarios legítimos.
- Usar tokens y CORS sin malentendidos.

## 1. Sin interfaz que esconda

Una página muestra lo que la diseñadora eligió. Una API entrega **datos** a cualquiera que sepa pedirlos: una aplicación móvil, un socio o un programa del atacante. Todo lo que devuelve se ve, aunque la aplicación no lo muestre.

OWASP tiene un Top 10 propio para APIs (2023). Los cinco primeros puestos son de autorización, autenticación y consumo: la inyección ni siquiera aparece con nombre propio.

![Cuatro controles en cada petición](../0-assets/03-controles-api.svg)

## 2. Campos de más

**De salida.** `return jsonify(usuario)` envía el registro entero: correo, teléfono, hash de la clave. La aplicación muestra solo el nombre, y basta abrir la consola del navegador para ver el resto.

**De entrada.** `usuario.update(request.json)` acepta lo que llegue. Alguien envía:

```json
{"telefono": "300…", "rol": "admin"}
```

Se llama **asignación masiva**. En 2012 permitió a un investigador agregar su clave a un proyecto ajeno en GitHub, y lo demostró en público.

La solución es la misma en ambos sentidos, una **lista cerrada de campos**:

```python
PUBLIC = ("nombre", "ciudad")
EDITABLE = {"telefono", "ciudad"}

return jsonify({field: user[field] for field in PUBLIC})
```

Ante un campo no permitido, **rechaza** con 400. Ignorarlo en silencio oculta errores y ataques.

## 3. Límites

Sin límites, una API permite probar miles de claves, copiar toda la base registro por registro o agotar un servicio que pagas por uso.

- **Peticiones por usuario** y por IP, con respuesta 429.
- **Tamaño** del cuerpo y de los archivos.
- **Paginación** con máximo: `?limite=1000000` no puede ser válido.
- **Tiempo** máximo por operación.

Límites más estrictos en lo delicado: iniciar sesión, recuperar cuenta, enviar códigos. Bloquear una **cuenta** tras varios fallos detiene al atacante y también le permite dejar fuera a otra persona; suele ser mejor ir aumentando la espera.

### Caso: Optus, 2022

Esta empresa australiana de telefonía dejó en internet una API que no pedía autenticación. Los identificadores eran consecutivos. Alguien los recorrió y extrajo datos de casi 10 millones de personas. Faltaron tres controles a la vez: autenticación, autorización y límites.

## 4. Tokens

Un **token opaco** es un valor aleatorio que el servidor busca en su base. Un **JWT** lleva los datos dentro, firmados.

| | Opaco | JWT |
| --- | --- | --- |
| Revocar | Se borra | Difícil: vale hasta vencer |
| Consultar la base | En cada petición | No hace falta |
| Contenido | Nada | Lo **lee cualquiera** |

Si usas JWT:

1. Fija el algoritmo en el servidor. Nunca lo tomes del token (`alg: none`).
2. Comprueba firma, vencimiento (`exp`), emisor (`iss`) y destinatario (`aud`).
3. Vida corta, de minutos, con un token de renovación que sí se pueda revocar.
4. No guardes secretos dentro.

Para una aplicación con un solo servidor, el token opaco es más simple y suele ser mejor.

## 5. CORS no es un firewall

La política de mismo origen impide que `otro.example` **lea** respuestas de tu API desde el navegador. **CORS** es la forma de **hacer excepciones** a esa regla. Dos malentendidos:

- «CORS protege mi API». No: solo afecta a navegadores. `curl` lo ignora.
- «Da error de CORS, pongo `*` y listo». Reflejar cualquier origen **con credenciales** permite a cualquier sitio leer datos con la sesión de tu usuario.

Lo correcto es una lista cerrada de orígenes conocidos.

## 6. Inventario

La versión `/v1/` que «ya nadie usa» sigue encendida, sin los controles de `/v2/`. Lo mismo ocurre con la API de pruebas conectada a datos reales. Documenta las rutas, por ejemplo con OpenAPI, y apaga lo viejo.

## ✅ Comprueba que lo entendiste

1. ¿Por qué es peor ignorar un campo no permitido que rechazarlo?
2. ¿Qué ves si decodificas un JWT sin conocer la clave?
3. ¿Qué límite pondrías a la búsqueda de tu dominio y por qué ese número?

[← Control de acceso](02-control-de-acceso.md) · [Siguiente: Configuración, SSRF y errores →](04-configuracion-ssrf-y-errores.md)
