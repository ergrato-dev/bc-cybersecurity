# 🧾 Integridad y HMAC

## 🎯 Objetivos

- Explicar por qué un hash solo no detiene a un atacante.
- Usar HMAC para comprobar integridad y origen.
- Elegir entre hash, HMAC y firma digital.

## 1. El límite del hash

Guardas `informe.pdf` y su SHA-256 en `informe.sha256`, en la misma carpeta. Alguien cambia el informe. ¿Lo detectas?

Solo si no tocó el segundo archivo. Un hash no lleva secreto: **quien modifica los datos puede recalcularlo**. Protege contra errores, no contra adversarios.

## 2. HMAC: un hash con clave

**HMAC** (RFC 2104) combina el mensaje con una clave secreta. Sin la clave no se puede producir un código válido.

```python
import hashlib, hmac

key = b"clave-de-32-bytes-generada-al-azar"
tag = hmac.new(key, b"pagar 50000 a Ana", hashlib.sha256).hexdigest()
```

Quien recibe el mensaje recalcula el código con la misma clave y compara. Si coincide, sabe dos cosas: el mensaje **no cambió** y lo produjo **alguien con la clave**.

Ya lo usaste: TOTP es un HMAC del tiempo.

![Hash, HMAC y firma](../0-assets/04-hash-hmac-firma.svg)

### ¿Por qué no `SHA256(clave + mensaje)`?

Parece equivalente y no lo es. Por la estructura interna de SHA-256, quien conoce ese resultado puede **extender** el mensaje, es decir, agregarle contenido y calcular el nuevo código sin saber la clave. Se llama ataque de extensión de longitud. HMAC aplica el hash dos veces, con la clave mezclada en ambas, y lo evita.

**Lección general**: combinar bien piezas seguras también es difícil. Usa construcciones estudiadas.

## 3. Elegir la herramienta

| Necesidad | Herramienta |
| --- | --- |
| Detectar daño accidental | Hash |
| Detectar alteración, y ambas partes comparten una clave | HMAC |
| Que **cualquiera** compruebe quién lo emitió | Firma digital (semana 06) |
| Además, que no se pueda leer | Cifrado autenticado (semana 05) |

HMAC tiene un límite: como ambos conocen la clave, cualquiera de los dos pudo crear el mensaje. Ante un tercero no demuestra **cuál** fue. La firma digital sí.

## 4. Usos reales

- **Webhooks**: el servicio de pagos firma cada aviso con HMAC. Si no lo compruebas, cualquiera puede enviarte un «pago aprobado».
- **Sesiones y tokens**: un JWT con `HS256` es un HMAC de su contenido. Se puede **leer**, pero no alterar.
- **Monitoreo de archivos**: una lista de huellas autenticada con HMAC detecta cambios en un servidor.

### Detalles que importan

1. Compara con `hmac.compare_digest`, no con `==`.
2. Incluye en el mensaje una **fecha o un número único**. De lo contrario, alguien puede reenviar un mensaje válido antiguo: es un ataque de repetición.
3. Usa una clave aleatoria de 32 bytes, distinta para cada propósito.
4. Calcula el código sobre los bytes **exactos** que recibiste, antes de interpretarlos.

## 5. Dónde guardar la clave

Si la clave está junto a los datos, quien altera los datos recalcula el código y volvemos al principio. La clave va en otro lugar: una variable de entorno, un gestor de secretos o, para un servidor vigilado, **otro equipo** que hace la comprobación.

## ✅ Comprueba que lo entendiste

1. ¿Qué detecta HMAC que un hash simple no?
2. Un aviso de pago válido llega dos veces. ¿HMAC lo detecta? ¿Qué falta?
3. ¿Por qué un HMAC no sirve como prueba ante un juez de cuál de las dos partes escribió el mensaje?

[← Guardar contraseñas](03-guardar-contrasenas.md) · [Ejercicios →](../2-ejercicios/01-avalancha-y-colisiones/README.md)
