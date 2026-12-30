# 🌐 HTTPS en producción

## 🎯 Objetivos

- Configurar un sitio para que solo funcione por HTTPS.
- Explicar qué ataque frenan HSTS y las cookies `Secure`.
- Evitar los errores más comunes al consumir servicios desde el código.

## 1. La primera visita

Escribes `banco.example` sin `https://`. Muchos navegadores prueban HTTPS primero, pero no se puede suponer. Si la primera petición sale por HTTP, el servidor responde «ve a HTTPS». Un intermediario puede quedarse con esa petición, hablar HTTPS con el banco y mostrarte HTTP a ti. Se llama **SSL stripping**, y se presentó en 2009.

**HSTS** lo impide. Es una cabecera:

```text
Strict-Transport-Security: max-age=31536000; includeSubDomains
```

Le dice al navegador: «durante un año, conmigo **solo** HTTPS». Desde entonces no sale ninguna petición HTTP, y las advertencias de certificado no se pueden saltar.

![HSTS cierra la primera petición](../0-assets/02-hsts.svg)

La primera visita sigue expuesta. Para cubrirla existe una **lista precargada** en los navegadores. Salir de ella tarda meses: empieza con `max-age` corto, comprueba todos los subdominios y luego sube.

## 2. Lista de despliegue

1. **Certificado automático** con ACME. Alerta si quedan menos de 15 días: significa que la renovación falló.
2. **Redirigir** HTTP a HTTPS con código 308 o 301.
3. **HSTS**.
4. **TLS 1.3 y 1.2**, nada anterior. El [generador de Mozilla](https://ssl-config.mozilla.org/) da la configuración para tu servidor.
5. **Cookies de sesión** con `Secure; HttpOnly; SameSite=Lax`. `Secure` impide que salgan por HTTP.
6. **Sin contenido mixto**: una página HTTPS que carga un script por HTTP entrega el control a quien lo altere. Los navegadores lo bloquean.
7. **Cadena completa**: envía también el certificado intermedio. Si falta, funciona en unos navegadores y falla en otros.
8. **Clave privada** con permisos mínimos, fuera del repositorio y de la imagen Docker.

### Caso: Firesheep, 2010

Muchos sitios usaban HTTPS solo para iniciar sesión y volvían a HTTP. La **cookie** de sesión viajaba a la vista. Esta extensión mostraba en un café las sesiones de los demás y permitía entrar con un clic. No descubrió nada nuevo: hizo visible un problema conocido. Poco después, los grandes sitios pasaron a HTTPS completo.

## 3. El error más frecuente en el código

Un programa se conecta a un servicio y falla con «certificate verify failed». Alguien encuentra esta «solución»:

```python
requests.get(url, verify=False)          # ❌
```

La conexión sigue cifrada, pero **con cualquiera**. Un intermediario presenta un certificado inventado y el programa le entrega las credenciales. El equivalente existe en todos los lenguajes: `curl -k`, `rejectUnauthorized: false`, `InsecureSkipVerify`.

La solución correcta depende de la causa:

| Causa | Solución |
| --- | --- |
| CA interna de la organización | Indicar esa CA: `verify="/ruta/ca.pem"` |
| Falta el intermedio | Corregir el **servidor** |
| Certificado vencido | Renovar |
| Nombre distinto | Usar el nombre correcto o emitir otro certificado |
| Reloj del equipo mal | Corregir la hora |

## 4. Comprobar desde fuera

- **[SSL Labs](https://www.ssllabs.com/ssltest/)** evalúa un sitio público.
- `openssl s_client -connect sitio:443 -servername sitio` muestra cadena, versión y algoritmos.
- Los registros de Certificate Transparency avisan de certificados que no pediste.

Evalúa sitios tuyos. Consultar la configuración pública de un sitio con el navegador es normal; lanzar herramientas de prueba contra terceros requiere permiso.

## ✅ Comprueba que lo entendiste

1. ¿Por qué redirigir a HTTPS no basta sin HSTS?
2. ¿Qué riesgo tiene activar `includeSubDomains` sin revisar?
3. Tu compañero usa `verify=False` «solo en desarrollo». ¿Qué le propones?

[← Cómo funciona TLS](01-tls.md) · [Siguiente: Amenaza cuántica →](03-amenaza-cuantica.md)
