# 🧬 Funciones hash

## 🎯 Objetivos

- Describir las propiedades de una función hash criptográfica.
- Diferenciar hash, cifrado y codificación.
- Elegir un algoritmo vigente y reconocer los retirados.

## 1. Una huella para los datos

Una **función hash** recibe datos de cualquier tamaño y devuelve un resumen de tamaño fijo. SHA-256 siempre produce 256 bits, ya sea que reciba una letra o una película.

```bash
printf 'hola' | sha256sum
# b221d9dbb083a7f33428d7c2a3c3198ae925614d70210e28716ccaa7cd4ddb79
printf 'Hola' | sha256sum
# e633f4fc79badea1dc5db970cf397c8248bac47cc3acf9915ba60b5d76b0e88f
```

Cambió una letra y el resultado no se parece en nada. Es el **efecto avalancha**: en promedio cambia la mitad de los bits.

![Efecto avalancha](../0-assets/01-avalancha.svg)

## 2. Tres ideas que se confunden

| | ¿Se revierte? | ¿Usa clave? | Para qué |
| --- | --- | --- | --- |
| Codificación (Base64) | Sí, cualquiera | No | Transportar datos |
| Cifrado (AES) | Sí, con la clave | Sí | Confidencialidad |
| Hash (SHA-256) | No | No | Integridad, identificación |

«Desencriptar un hash» no existe. Lo que hacen los sitios que «descifran MD5» es **buscar** el hash en una lista de entradas ya calculadas.

## 3. Propiedades necesarias

| Propiedad | Significa | Si falla |
| --- | --- | --- |
| Resistencia a preimagen | Dado un hash, no se puede hallar una entrada que lo produzca | Se recuperan datos |
| Resistencia a segunda preimagen | Dado un archivo, no se puede hallar **otro** con el mismo hash | Se sustituye un archivo conocido |
| Resistencia a colisiones | No se puede hallar **ningún par** con el mismo hash | Se firma uno y se usa el otro |

Las colisiones **existen** siempre: hay infinitas entradas y salidas limitadas. Lo que se exige es que encontrarlas sea inviable.

### Por qué las colisiones cuestan la mitad de los bits

En un grupo de 23 personas, la probabilidad de que dos cumplan años el mismo día supera el 50 %. Buscar **cualquier** pareja es mucho más fácil que buscar una fecha concreta. Con un hash de *n* bits, una colisión toma alrededor de 2^(n/2) intentos, no 2^n.

| Hash | Preimagen | Colisión |
| --- | ---: | ---: |
| 32 bits | 2^32 | 2^16: unos 65.000 |
| 128 bits | 2^128 | 2^64 |
| 256 bits | 2^256 | 2^128: inviable |

En el ejercicio 01 encontrarás una colisión de 32 bits en segundos.

## 4. Qué usar

| Algoritmo | Estado | Uso |
| --- | --- | --- |
| MD5 | Roto: colisiones en segundos | Ninguno de seguridad |
| SHA-1 | Roto: colisión pública desde 2017 | Ninguno nuevo; NIST pide retirarlo antes de 2031 |
| SHA-256, SHA-512 | Vigentes | Opción general |
| SHA-3 | Vigente, diseño distinto | Alternativa a SHA-2 |
| BLAKE2, BLAKE3 | Vigentes, muy rápidos | Archivos grandes |

### Caso: Flame, 2012

Este malware de espionaje aprovechó colisiones de MD5 para fabricar un certificado que parecía firmado por Microsoft. Con él se hizo pasar por una actualización de Windows. La debilidad se conocía desde años antes: seguir aceptando un algoritmo viejo «porque todavía funciona» tuvo consecuencias.

## 5. Dónde los usas sin verlos

- **Git**: identifica cada commit por su hash.
- **Descargas**: el sitio publica el SHA-256 y comparas.
- **Gestores de paquetes**: `uv.lock` y `pnpm-lock.yaml` guardan el hash de cada dependencia. Si alguien altera el paquete, la instalación falla.
- **Contenedores**: `imagen@sha256:…` identifica un contenido exacto.

Comparar un hash publicado **en el mismo servidor** que el archivo solo detecta errores de descarga. Quien controle el servidor cambia ambos. Contra un atacante hace falta una firma, o un hash obtenido por otro canal.

## ✅ Comprueba que lo entendiste

1. ¿Por qué no se puede «desencriptar» SHA-256?
2. Un hash de 64 bits, ¿cuántos intentos necesita para una colisión?
3. El sitio de descarga publica archivo y hash juntos. ¿Contra qué protege y contra qué no?

[← Semana](../README.md) · [Siguiente: Ataques a hashes →](02-ataques-a-hashes.md)
