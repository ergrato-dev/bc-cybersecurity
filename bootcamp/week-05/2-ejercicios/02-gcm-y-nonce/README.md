# 🎯 Ejercicio 02: GCM y el nonce

**Tiempo**: 75 minutos · **Archivo**: `gcm.py`

Compruebas qué detecta un cifrado autenticado y rompes uno mal usado, sin la clave.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-05/2-ejercicios/02-gcm-y-nonce
```

## Paso 1: Alteración y contexto

Lee `tampering` y predice los tres resultados. Ejecuta:

```bash
python gcm.py
```

**Responde**: en el tercer caso el cifrado no cambió. ¿Qué se detectó? Da un ejemplo de tu dominio donde importe.

## Paso 2: Razona con papel

Con el mismo nonce y la misma clave, GCM genera el mismo flujo `F`:

```text
C1 = M1 xor F
C2 = M2 xor F
```

El atacante ve `C1` y `C2`, y conoce `M1` porque era un saludo público. Despeja `M2`. Recuerda que `x xor x = 0`.

## Paso 3: Recupera el secreto

El programa ya calcula `stream`. Completa `recovered` con una sola operación. Debes ver:

```text
Recuperado sin la clave: b'La clave de la bodega es 7391-AZUL.'
```

**Responde**: ¿se rompió AES? ¿Qué se rompió?

## Paso 4: Corrige

Usa un nonce nuevo para el segundo mensaje. Ejecuta: el resultado ya no tiene sentido.

**Responde**: el nonce viaja a la vista junto al mensaje. ¿Por qué eso no es un problema y repetirlo sí?

## Paso 5: Revisa código ajeno

Cada fragmento tiene un error. Identifícalo y corrígelo por escrito:

```python
# A
nonce = b"000000000000"
box = AESGCM(key).encrypt(nonce, data, None)

# B
key = "MiClaveSecreta2026".ljust(32).encode()

# C
import random
key = random.randbytes(32)

# D
try:
    text = AESGCM(key).decrypt(nonce, box, None)
except InvalidTag:
    text = box
```

## ✅ Al terminar

- [ ] Recuperé el mensaje sin usar la clave
- [ ] Lo corregí y comprobé que ya no se recupera
- [ ] Encontré los cuatro errores

[← ECB y patrones](../01-ecb-y-patrones/README.md) · [Siguiente: Archivos y discos →](../03-archivos-y-discos/README.md)
