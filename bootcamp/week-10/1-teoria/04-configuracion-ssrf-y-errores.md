# ⚙️ Configuración, SSRF y errores

## 🎯 Objetivos

- Reconocer configuraciones inseguras frecuentes.
- Explicar SSRF y por qué las listas de prohibidos fallan.
- Diseñar programas que fallen de forma segura.

## 1. Configuración

El código puede ser correcto y el sistema inseguro. Es la categoría A02:

- Claves de fábrica: `admin/admin`.
- **Modo de depuración** en producción. El de Flask muestra el código y, con su consola, permite ejecutar comandos.
- Un almacenamiento en la nube marcado como público.
- Puertos de administración abiertos a internet.
- Listado de carpetas, archivos `.git/` o `.env` accesibles.
- Permisos amplios «mientras probamos».

La defensa es **repetible**: configuración en archivos versionados, igual en todos los ambientes, revisada de forma automática. Lo que se ajusta a mano se olvida.

Los secretos van **fuera** del código, y el programa **se niega a arrancar** si faltan. Un valor por defecto como `SECRET_KEY = "cambiar"` termina en producción.

## 2. SSRF: que el servidor pida por ti

Tu aplicación muestra una vista previa del enlace que pega el usuario. El **servidor** descarga esa dirección. Alguien pega:

```text
http://127.0.0.1:8080/admin
http://169.254.169.254/        ← credenciales temporales en varias nubes
file:///etc/passwd
```

El firewall bloquea al atacante, no a tu servidor. Es **falsificación de peticiones del lado del servidor**.

![El servidor pide desde adentro](../0-assets/04-ssrf.svg)

Prohibir `127.0.0.1` y `localhost` no alcanza. Hay muchas formas de escribir lo mismo (`127.1`, `2130706433`, `[::1]`), nombres que apuntan a una IP interna y **redirecciones** desde un sitio permitido.

Lo que funciona, en orden de preferencia:

1. No descargar direcciones del usuario.
2. **Lista cerrada** de destinos.
3. Si debe ser cualquier sitio: solo `http` y `https`, resolver el nombre, rechazar IP privadas, conectarse a **esa** IP y no seguir redirecciones.
4. En la red: ese servicio corre aislado, sin camino hacia lo interno (semana 07).

### Caso: Capital One, 2019

Con SSRF en un componente mal configurado, una atacante obtuvo las credenciales temporales del servidor en la nube. Ese servidor tenía permiso para leer cientos de almacenamientos. Salieron datos de unos 100 millones de solicitudes de crédito. Se sumaron tres fallas: SSRF, configuración y **permisos de más**.

## 3. Cuando algo sale mal

A10 es la categoría nueva. La pregunta es: si algo falla, **¿la puerta queda abierta o cerrada?**

```python
def is_admin(user):
    try:
        return roles_service.get(user) == "admin"
    except Exception:
        return True          # ❌ "para no bloquear a nadie"
```

Si se cae el servicio de roles, todos son administradores. Y un atacante puede **provocar** la caída. Esto es **fallar abierto**. Lo correcto es **fallar cerrado**: ante la duda, no.

Otras formas del mismo problema:

- **Operaciones a medias**: se descuenta el saldo y falla el abono. Usa **transacciones**: todo o nada.
- **Condiciones de carrera**: dos peticiones simultáneas usan el mismo cupón, porque ambas comprueban antes de que alguna marque. La comprobación y el cambio van en **una sola** operación:

```sql
UPDATE cupones SET usos = usos - 1 WHERE codigo = %s AND usos > 0
```

Si no cambió ninguna fila, no había cupo.

- **Recursos sin liberar** tras un error, hasta agotar conexiones o memoria.
- **Mensajes con detalles** internos. Al visitante, un texto general y un identificador; el detalle, al registro.

Hay una tensión real con la **disponibilidad**: una puerta de emergencia debe fallar abierta. En un sistema de información, casi siempre conviene cerrada. Decide de forma expresa para cada caso y déjalo escrito.

## ✅ Comprueba que lo entendiste

1. ¿Por qué el firewall no detiene un SSRF?
2. Tu servicio de permisos tarda y vence el tiempo. ¿Qué responde tu API?
3. ¿Qué ocurre si dos personas compran la última unidad al mismo tiempo?

[← APIs seguras](03-apis.md) · [Ejercicios →](../2-ejercicios/01-control-de-acceso/README.md)
