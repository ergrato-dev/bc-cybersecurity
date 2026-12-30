# 🔢 Ejercicio 01: RSA y Diffie-Hellman

**Tiempo**: 75 minutos · **Archivo**: `toy.py`

Trabajas con números pequeños para ver el mecanismo y romperlo. **Nada de este código sirve para proteger datos.**

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-06/2-ejercicios/01-rsa-y-diffie-hellman
```

## Paso 1: En papel

Con `p = 5`, `q = 11` y `e = 3`, calcula `n`, `φ` y `d`. Cifra el número 4 y descífralo. Comprueba:

```bash
python -c "from toy import make_rsa; n, e, d = make_rsa(5, 11, 3); print(n, d, pow(4, e, n), pow(pow(4, e, n), d, n))"
```

**Responde**: ¿cuáles de los valores `p, q, n, φ, e, d` se publican? ¿Qué pasa si se filtra solo `φ`?

## Paso 2: El mismo mensaje

```bash
python toy.py
```

El 65 se cifró dos veces con igual resultado. Un sistema cifra así la respuesta «1 = sí, 2 = no» con una clave pública.

**Responde**: ¿cómo descubres la respuesta sin la clave privada? ¿Qué agrega OAEP para impedirlo?

## Paso 3: Roba la clave privada

`steal_private_key` solo recibe la clave pública. Completa las dos líneas que faltan y ejecuta.

**Responde**: anota el tiempo de cada tamaño. Al agregar unos 14 bits a `n`, ¿por cuánto se multiplicó aproximadamente el trabajo? ¿Por qué esto no amenaza a 3072 bits?

## Paso 4: Un primo repetido

Dos routers generaron sus claves con poco azar:

```bash
python -c "
import math
router_1, router_2 = 1000003 * 1000033, 1000003 * 1000037
print(math.gcd(router_1, router_2))"
```

**Responde**: ¿qué obtuviste y cuánto tardó? ¿Se factorizó algo? Relaciónalo con el caso de 2012.

## Paso 5: El intermediario

En `man_in_the_middle`, calcula lo que obtiene Mallory con cada persona. Las dos últimas líneas deben decir `False` y `True`.

**Responde**:

1. ¿Ana puede notar algo solo con los números que recibe?
2. ¿Qué tendría que hacer Luis con su valor antes de enviarlo?
3. ¿Qué necesita Ana para comprobarlo?

## ✅ Al terminar

- [ ] Resolví RSA en papel
- [ ] Obtuve la clave privada a partir de la pública
- [ ] Explico qué detiene a Mallory y qué no

[← Teoría](../../1-teoria/04-certificados-y-pki.md) · [Siguiente: Firmas →](../02-firmas/README.md)
