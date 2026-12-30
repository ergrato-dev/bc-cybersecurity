# ✍️ Firmas digitales

## 🎯 Objetivos

- Explicar qué garantiza una firma y qué no.
- Firmar y verificar con un algoritmo vigente.
- Reconocer errores comunes al verificar.

## 1. Qué es

Una **firma digital** es un valor calculado con la clave **privada** sobre un mensaje. Cualquiera la comprueba con la **pública**. Da tres garantías:

- **Integridad**: el mensaje no cambió.
- **Autenticidad**: lo firmó quien tiene la clave privada.
- **No repudio**: a diferencia de HMAC, nadie más pudo crearla.

No da **confidencialidad**: el mensaje sigue siendo legible.

No es la imagen de una firma escaneada. Esa imagen se copia y se pega en cualquier documento; una firma digital solo es válida para **esos** bytes.

## 2. Cómo se hace

Se firma el **hash** del mensaje, no el mensaje completo. Por eso las colisiones de la semana 04 importan: si dos documentos comparten hash, la firma de uno sirve para el otro.

| Algoritmo | Observación |
| --- | --- |
| Ed25519 | Opción recomendada: rápida, claves y firmas cortas, difícil de usar mal |
| ECDSA | Muy extendida; necesita un número único en cada firma |
| RSA-PSS | Vigente, claves grandes |
| RSA con PKCS#1 v1.5 | Todavía común por compatibilidad |

```python
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

private = Ed25519PrivateKey.generate()
signature = private.sign(b"acta 14: aprobada")

try:
    private.public_key().verify(signature, b"acta 14: aprobada")
except InvalidSignature:
    print("alterada o de otra persona")
```

`verify` no devuelve `True`: **lanza una excepción** si falla. Capturarla y seguir como si nada es una vulnerabilidad real y frecuente.

### Caso: PlayStation 3, 2010

Sony firmaba el software de la consola con ECDSA, que exige un número aleatorio **distinto** en cada firma. Usaron siempre el mismo. Con dos firmas y un poco de álgebra se despejó la clave privada. Ed25519 evita el problema: calcula ese número a partir de la clave y del mensaje.

## 3. Dónde están

- **Actualizaciones** del sistema operativo y de aplicaciones.
- **Commits y etiquetas** de Git.
- **Certificados** de los sitios web.
- **Passkeys** (semana 02): el servidor envía un reto y tu dispositivo lo firma.
- **Facturación electrónica** y trámites con entidades públicas.

En Colombia, la Ley 527 de 1999 reconoce los mensajes de datos y las firmas digitales. Para efectos legales, no toda firma técnica equivale a la que define la ley, que se apoya en entidades de certificación autorizadas. Si tu caso tiene consecuencias jurídicas, pide asesoría.

## 4. Errores al verificar

1. **Tomar la clave pública del mismo paquete que el mensaje.** El atacante firma con la suya y adjunta su pública. La verificación «pasa».
2. **Usar los datos antes de verificar.** El contenido malicioso ya fue procesado.
3. **No firmar el contexto.** Una firma válida sobre «sí» sirve para cualquier pregunta.
4. **Aceptar versiones viejas.** Una actualización antigua, con una falla conocida, conserva su firma válida. Hay que comparar la versión.
5. **Dejar que el mensaje elija el algoritmo.** Los primeros verificadores de JWT aceptaban `"alg": "none"`: sin firma.

![Qué se comprueba, en orden](../0-assets/03-verificar.svg)

## 5. La pregunta que falta

Verificaste con la clave pública de Ana. ¿Cómo sabes que es de Ana? Si te llegó por el mismo canal que el mensaje, no lo sabes. Ese es el problema que resuelve la infraestructura de clave pública.

## ✅ Comprueba que lo entendiste

1. ¿En qué se diferencia de un HMAC ante un tercero?
2. Un programa incluye su archivo, su firma y su clave pública en el mismo ZIP. ¿Qué garantiza?
3. ¿Qué agregarías a la firma de una orden de pago para que no se use dos veces?

[← Diffie-Hellman](02-diffie-hellman.md) · [Siguiente: Certificados y PKI →](04-certificados-y-pki.md)
