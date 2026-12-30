# 🧱 Modos y autenticación

## 🎯 Objetivos

- Explicar por qué ECB revela patrones.
- Usar AES-GCM y describir qué ocurre si se repite un nonce.
- Diferenciar cifrado de cifrado autenticado.

## 1. ¿Y si el mensaje mide más de 16 bytes?

AES cifra un bloque. El **modo de operación** dice cómo cifrar muchos.

### ECB: bloque por bloque

Cada bloque se cifra por separado. **Bloques iguales producen cifrados iguales**, así que la estructura queda a la vista. Una imagen cifrada en ECB sigue reconociéndose.

![ECB conserva la forma; un modo correcto no](../0-assets/02-ecb-vs-gcm.svg)

Es el error de Adobe de la semana 04: contraseñas iguales, valores iguales.

### CBC: encadenar

Cada bloque se mezcla con el cifrado anterior. El primero usa un **vector de inicialización (IV)** aleatorio. Oculta los patrones, pero **no detecta cambios**: alterar un byte del cifrado altera de manera predecible el bloque siguiente. Además, si el servidor revela si el relleno era correcto, se puede descifrar sin la clave (*padding oracle*).

### CTR: generar un flujo

Cifra un contador —1, 2, 3…— y combina el resultado con el mensaje por XOR. Es una libreta de un solo uso generada por AES. Hereda su regla: no repetir.

## 2. Cifrado autenticado: GCM

**AES-GCM** es CTR más un código de autenticación. Al descifrar comprueba primero la **etiqueta** de 16 bytes. Si cambió un solo bit, devuelve error y **ningún dato**.

```python
import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

key = AESGCM.generate_key(bit_length=256)
nonce = os.urandom(12)                         # nuevo en cada mensaje
box = AESGCM(key).encrypt(nonce, b"nota: 4.5", b"estudiante=81")
AESGCM(key).decrypt(nonce, box, b"estudiante=81")
```

| Pieza | ¿Secreta? | Regla |
| --- | :---: | --- |
| Clave | Sí | Aleatoria, 32 bytes |
| Nonce | No | **Jamás repetir con la misma clave** |
| Datos asociados (AAD) | No | Van a la vista, pero autenticados |
| Etiqueta | No | La comprueba la biblioteca |

Esta familia se llama **AEAD**: cifrado autenticado con datos asociados. ChaCha20-Poly1305 es otra. **Para código nuevo, usa siempre un AEAD.**

### Para qué sirven los datos asociados

Dos filas cifradas: la nota de Ana y la de Luis. Alguien con acceso a la base, sin la clave, **intercambia** los valores cifrados. Cada uno se descifra sin error. Si al cifrar incluiste `estudiante=81` como dato asociado, el intercambio se detecta: el cifrado queda atado a su contexto.

## 3. El nonce: la regla que no se negocia

Si repites nonce y clave en GCM:

1. **Se pierde la confidencialidad.** Los dos mensajes usaron el mismo flujo; su XOR lo elimina.
2. **Se pierde la autenticación.** Se puede deducir la clave interna de la etiqueta y falsificar mensajes.

Con nonces aleatorios de 12 bytes, el riesgo de repetir es despreciable hasta unos 2^32 mensajes por clave. Después se cambia la clave.

Errores que lo provocan: un nonce fijo «para simplificar», un contador que se reinicia al reiniciar el equipo, o restaurar una máquina virtual desde una copia y repetir su estado.

### Caso: KRACK, 2017

La falla en WPA2 no rompió AES. Un atacante reenviaba un paso de la negociación y lograba que el dispositivo **reinstalara la clave y reiniciara el contador**. Se repetían nonces y el tráfico quedaba expuesto. Miles de millones de dispositivos necesitaron actualización.

## 4. Cómo elegir

| Situación | Opción |
| --- | --- |
| Archivos, campos, mensajes | AES-256-GCM o ChaCha20-Poly1305 |
| No puedes garantizar nonces únicos | AES-GCM-SIV, tolera la repetición mejor |
| Disco completo | XTS, lo elige el sistema (tema 4) |
| Heredas CBC | Agrega HMAC sobre el cifrado y planea migrar |
| ECB | Nunca para datos |

## ✅ Comprueba que lo entendiste

1. ¿Cómo sabrías, sin la clave, que una base de datos usa ECB?
2. Un compañero guarda el nonce junto al cifrado. ¿Está mal?
3. ¿Qué dato pondrías como asociado al cifrar el teléfono de un cliente?

[← Cifrado simétrico](01-cifrado-simetrico.md) · [Siguiente: Administrar claves →](03-administrar-claves.md)
