# 🗝️ Administrar claves

## 🎯 Objetivos

- Obtener una clave correcta a partir de azar o de una contraseña.
- Aplicar cifrado de sobre y explicar su ventaja al rotar.
- Ubicar una clave según el ataque que se quiere resistir.

## 1. El problema se movió

Cifraste 10 GB. Ahora tienes que proteger 32 bytes. Es una mejora enorme, pero el riesgo no desapareció: **cambió de lugar**. Quien tenga la clave tiene los datos; si se pierde, no hay datos.

## 2. De dónde sale una clave

**Azar criptográfico.** `secrets.token_bytes(32)` o `AESGCM.generate_key(256)`. Nunca `random`, que es predecible: fue hecho para simulaciones.

**Una contraseña.** No se usa directamente como clave: es corta y poco aleatoria. Pasa por una **función de derivación (KDF)** lenta, con sal.

```python
import secrets
from argon2.low_level import Type, hash_secret_raw

salt = secrets.token_bytes(16)
key = hash_secret_raw(b"canta lento perro azul", salt, time_cost=3,
                      memory_cost=65536, parallelism=1, hash_len=32, type=Type.ID)
```

Es Argon2id otra vez, con otro propósito: antes comparabas el resultado, ahora lo **usas** como clave. Aquí conviene un costo más alto, porque abrir una copia de seguridad ocurre pocas veces y puede tardar un segundo. La sal y los parámetros se guardan junto al archivo; sin ellos no se puede repetir el cálculo.

## 3. Cifrado de sobre

Cifraste 500 GB con una clave derivada de tu contraseña y ahora quieres cambiarla. ¿Descifras y vuelves a cifrar todo?

El **cifrado de sobre** usa dos claves:

- **DEK** (clave de datos): aleatoria, cifra el contenido.
- **KEK** (clave de claves): cifra solo la DEK.

![Cifrado de sobre](../0-assets/03-sobre.svg)

Cambiar la contraseña es descifrar 32 bytes con la KEK vieja y cifrarlos con la nueva. Los 500 GB no se tocan. Así funcionan LUKS, BitLocker, los gestores de contraseñas y los servicios de claves en la nube.

También permite **varias puertas**: la misma DEK cifrada con tu contraseña y, aparte, con un código de recuperación.

> **Límite**: si alguien ya copió la DEK, cambiar la contraseña no lo deja fuera. Ahí sí hay que volver a cifrar con una DEK nueva.

## 4. Dónde vive la clave

| Lugar | Resiste | No resiste |
| --- | --- | --- |
| En el código | Nada | Cualquiera que vea el repositorio, para siempre: queda en el historial |
| Variable de entorno | Filtración del código | Acceso al servidor |
| Gestor de secretos | Lo anterior, con registro de uso | Una aplicación comprometida que puede pedirla |
| Módulo de hardware (HSM, TPM) | Copia de la clave | Uso indebido mientras el equipo está tomado |
| En la cabeza de alguien | Robo del equipo | Olvido, coacción, ausencia de esa persona |

La pregunta útil no es «¿es seguro?», sino «**¿quién tendría que caer para que esta clave caiga?**».

### Caso: secretos en repositorios

Es de los errores más frecuentes: una clave se sube a un repositorio público y hay programas que las buscan sin descanso. Borrarla en el siguiente commit no sirve, porque sigue en el historial. **La respuesta correcta es revocarla y crear otra**; limpiar el historial viene después.

## 5. Ciclo de vida

1. **Generar** con azar criptográfico.
2. **Distribuir** por un canal seguro, a quien la necesite.
3. **Usar** para un solo propósito. No reutilices la clave de cifrado para firmar.
4. **Rotar** cada cierto tiempo y ante cualquier sospecha.
5. **Respaldar**: una copia separada de los datos. Prueba que funciona.
6. **Destruir**. Sin la clave, los datos cifrados son irrecuperables. Se llama **borrado criptográfico** y permite «borrar» terabytes en un instante.

Un identificador de versión en cada archivo (`"key_id": 3`) hace posible rotar: indica con qué clave se cifró cada uno.

## ✅ Comprueba que lo entendiste

1. ¿Por qué una KDF para cifrar un archivo puede ser más lenta que la de un inicio de sesión?
2. Cambias la contraseña de tu disco cifrado. ¿Por qué tarda un segundo y no horas?
3. Subiste una clave a un repositorio privado de cinco personas. ¿La revocas? Justifica.

[← Modos y autenticación](02-modos-y-autenticacion.md) · [Siguiente: Datos en reposo →](04-datos-en-reposo.md)
