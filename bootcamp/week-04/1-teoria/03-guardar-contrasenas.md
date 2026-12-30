# 🔒 Guardar contraseñas

## 🎯 Objetivos

- Explicar qué hace lento a un hash de contraseñas y para quién.
- Configurar Argon2id con una referencia actual y medirlo.
- Migrar un sistema antiguo sin pedir a todos que cambien su clave.

## 1. Lento a propósito

Al iniciar sesión, un usuario espera un hash. No nota la diferencia entre 0,000001 y 0,1 segundos. El atacante calcula miles de millones y sí la nota: **cada unidad de costo se le multiplica**.

El factor decisivo es la **memoria**. Una tarjeta gráfica tiene miles de núcleos, pero poca memoria para cada uno. Si cada intento exige 19 MiB, no puede usarlos todos a la vez.

| Función | Costo ajustable | Observación |
| --- | --- | --- |
| Argon2id | Memoria, vueltas, paralelismo | Primera opción (RFC 9106) |
| scrypt | Memoria y CPU | Buena si no hay Argon2; está en `hashlib` |
| bcrypt | CPU | Sistemas existentes; solo toma 72 bytes |
| PBKDF2 | Vueltas | Cuando se exige FIPS; poco costo de memoria |
| SHA-256 simple | Ninguno | ❌ No sirve para contraseñas |

Valores mínimos de OWASP, consultados en diciembre de 2026:

- **Argon2id**: 19 MiB de memoria, 2 vueltas, paralelismo 1.
- **scrypt**: N = 2^17, r = 8, p = 1.
- **bcrypt**: factor 10 o más.
- **PBKDF2-HMAC-SHA-256**: 600.000 vueltas.

Son un **piso**. Mide en tu servidor y sube mientras el inicio de sesión siga siendo cómodo.

> En la semana 02, el proyecto usaba scrypt con `n=2**14` para que las pruebas fueran rápidas. Está por debajo de ese mínimo: ahora sabes por qué no debe copiarse a producción.

## 2. Anatomía de lo que se guarda

```text
$argon2id$v=19$m=19456,t=2,p=1$bWlzYWx0ZWphcmRvcw$Vn1…
 │         │    │                │                   └ hash
 │         │    │                └ sal
 │         │    └ memoria en KiB, vueltas, paralelismo
 │         └ versión
 └ algoritmo
```

Todo lo necesario para verificar viaja en una sola cadena. Eso permite tener usuarios con parámetros distintos y subir el costo con el tiempo.

![Del registro a la verificación](../0-assets/03-argon2id.svg)

## 3. Con una biblioteca, no a mano

```python
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

hasher = PasswordHasher(memory_cost=19456, time_cost=2, parallelism=1)

stored = hasher.hash("canta lento perro azul")   # genera la sal
try:
    hasher.verify(stored, "canta lento perro azul")
    if hasher.check_needs_rehash(stored):        # ¿cambiaron los parámetros?
        stored = hasher.hash("canta lento perro azul")
except VerifyMismatchError:
    print("incorrecta")
```

La biblioteca genera la sal, compara en **tiempo constante** y avisa si conviene recalcular. Son tres cosas fáciles de hacer mal.

**Tiempo constante**: comparar con `==` puede terminar antes si difiere el primer carácter. Midiendo muchas respuestas, esa diferencia filtra información. `hmac.compare_digest` tarda lo mismo en todos los casos.

## 4. Pepper

Un **pepper** es un secreto común a todas las contraseñas, guardado **fuera** de la base de datos: en un gestor de secretos o un módulo de hardware. Si roban solo la base, no pueden ni empezar a adivinar.

Suma defensa, con costos: si se pierde, nadie puede entrar; y rotarlo exige planearlo. Es un complemento, nunca un sustituto de Argon2id.

## 5. Migrar un sistema viejo

Heredas una base con SHA-256 y no conoces las contraseñas. Hay dos caminos, que se combinan:

1. **Al iniciar sesión.** La persona escribe su clave, verificas con el método viejo y, si acierta, guardas Argon2id. Es sencillo, pero quien no vuelve a entrar queda desprotegido.
2. **Envolver.** Calculas `Argon2id(hash_viejo)` para **todos** hoy mismo. Verificas aplicando ambos pasos. En el siguiente ingreso, lo cambias por `Argon2id(clave)`.

El segundo protege de inmediato a los inactivos. En ambos casos, elimina los hashes viejos, **también de las copias de seguridad** cuando venza su retención.

## 6. Lo que nunca se hace

- Enviar la contraseña por correo. Si el sistema puede enviártela, la guarda de forma recuperable.
- Registrarla en logs, ni siquiera en desarrollo.
- Inventar un esquema propio, como «SHA-256 mil veces al revés».

## ✅ Comprueba que lo entendiste

1. Un sitio te envía tu clave olvidada en un correo. ¿Qué sabes de cómo la guarda?
2. ¿Por qué la memoria frena más a una GPU que las vueltas?
3. ¿Qué usuarios quedan expuestos si solo migras al iniciar sesión?

[← Ataques a hashes](02-ataques-a-hashes.md) · [Siguiente: Integridad y HMAC →](04-integridad-y-hmac.md)
