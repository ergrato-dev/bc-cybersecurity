# 📖 Ejercicio 02: Ataque de diccionario

**Tiempo**: 75 minutos · **Archivo**: `crack.py`

Atacas contraseñas inventadas para medir qué aporta la sal y qué aporta un hash lento.

> ⚖️ Solo trabajas con hashes que generas tú. Usar estas técnicas sobre datos ajenos sin autorización es delito.

```bash
docker compose -f labs/compose.yaml run --rm lab
cd week-04/2-ejercicios/02-ataque-de-diccionario
```

## Paso 1: Predice

Lee `USERS` y `WORDS`. Antes de ejecutar, escribe qué usuarios caerán y cuáles no.

## Paso 2: Ejecuta

```bash
python crack.py
```

Completa con tus números:

| Método | Recuperadas | Hashes calculados | Tiempo por hash |
| --- | --- | ---: | ---: |
| SHA-256 sin sal | | | |
| SHA-256 con sal | | | |
| scrypt con sal | | | |

**Responde**:

1. ¿Por qué el número de hashes sube con sal si el diccionario es el mismo?
2. La sal no impidió recuperar la clave de ana. ¿Qué impidió entonces?
3. ¿Cuántas veces más lento es scrypt en tu equipo?

## Paso 3: Agrega una regla

`Futbol2026` resistió. Agrega en `candidates` la regla de mayúscula inicial y año, de 2020 a 2026. Ejecuta de nuevo.

**Responde**: tiene mayúscula, minúsculas, números y 10 caracteres. Cumpliría la política de muchos sitios. ¿Qué concluyes sobre exigir «composición»?

## Paso 4: El que no cae

raul usa una clave aleatoria de gestor.

**Responde**: ¿tendría problemas aunque el sitio guardara SHA-256 sin sal? ¿Y ana, aunque el sitio usara scrypt? ¿Qué parte de la defensa le toca a cada quien?

## Paso 5: Una herramienta real

John the Ripper automatiza lo que acabas de programar. Crea un hash propio y audítalo:

```bash
mkdir -p ~/.john && cd /tmp
printf 'prueba:%s\n' "$(openssl passwd -1 'Dragon1')" > propios.txt
printf 'dragon\nfutbol\n' > palabras.txt
john --wordlist=palabras.txt propios.txt
john --wordlist=palabras.txt --rules propios.txt
john --show propios.txt
```

La primera ejecución falla y la segunda, con reglas, acierta.

Compara la velocidad de dos formatos:

```bash
john --test=1 --format=md5crypt
john --test=1 --format=bcrypt
```

**Responde**: ¿cuál prueba más claves por segundo (`c/s real`)? El segundo usa factor 5; OWASP recomienda 10 o más, y cada unidad **duplica** el trabajo. ¿Cuántas veces más lento sería con 10?

## ✅ Al terminar

- [ ] Tabla completa con mis mediciones
- [ ] La regla nueva recupera `Futbol2026`
- [ ] Explico qué aporta la sal, qué aporta la lentitud y qué aporta el usuario

[← Avalancha y colisiones](../01-avalancha-y-colisiones/README.md) · [Siguiente: Argon2id y HMAC →](../03-argon2id-y-hmac/README.md)
