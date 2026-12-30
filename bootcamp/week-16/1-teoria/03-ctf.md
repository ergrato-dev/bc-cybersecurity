# 🏴 Capture The Flag

## 🎯 Objetivos

- Reconocer los formatos y categorías de un CTF.
- Aplicar un método cuando no sabes por dónde empezar.
- Escribir una solución que otra persona aprenda leyendo.

## 1. Qué es

Un **CTF** es una competencia legal en la que cada reto esconde un texto, la **bandera**: `FLAG{ejemplo}`. Encontrarla demuestra que resolviste el problema.

| Formato | Cómo funciona |
| --- | --- |
| **Por retos** (*jeopardy*) | Categorías con puntaje. El de esta semana |
| **Ataque y defensa** | Cada equipo protege sus servicios y prueba los demás |
| **Máquinas** | Un sistema completo para practicar, a tu ritmo |

## 2. Categorías

![Categorías y semanas](../0-assets/03-categorias.svg)

| Categoría | Qué se practica | Semanas |
| --- | --- | --- |
| Criptografía | Usos incorrectos de algoritmos buenos | 04, 05, 06 |
| Web | Peticiones, sesiones, permisos | 09, 10 |
| Forense | Archivos, metadatos, registros | 13, 14 |
| Fuentes abiertas | Información pública | 03, 13 |
| Varios | Codificaciones, contenedores, ingenio | 15 |

En los CTF también hay retos de binarios e ingeniería inversa, que aquí no se incluyen.

## 3. Cuando no sabes por dónde empezar

1. **Lee el enunciado dos veces.** El título suele ser una pista.
2. **Identifica qué tienes**: `file`, `head`, `xxd`. La extensión puede mentir.
3. **Escribe una hipótesis**, con la semana del bootcamp a la que se parece.
4. **Pruébala** con lo más simple.
5. **Límite de tiempo**: 15 minutos sin avanzar, cambia de reto. Vuelve después.
6. **Anota** lo que intentaste. También lo que falló.

Los retos muestran errores de **uso**: una clave repetida, una firma que nadie comprobó, un archivo «borrado». Casi nunca hay que romper un algoritmo, y en la vida real tampoco.

## 4. Trabajar en equipo

Repartan retos por afinidad y pónganse de acuerdo en un lugar para anotar. Quien termina, explica a otra persona cómo lo hizo. Si solo una persona resuelve, el equipo no aprendió.

## 5. Reglas

- El blanco son los retos, nunca la plataforma ni los otros participantes.
- No se comparten banderas. Una pista, sí.
- Una solución encontrada en internet o dada por una IA no demuestra nada: tendrás que repetirla en vivo.

## 6. El *write-up*

Es la explicación de cómo resolviste un reto, y sirve como muestra de trabajo cuando buscas empleo:

1. Qué se veía al principio.
2. Qué pensaste y qué descartaste.
3. Los pasos, que otra persona pueda repetir.
4. **Qué error real representa** y cómo se evita.

El cuarto punto convierte un juego en aprendizaje. Publícalo solo cuando la competencia haya terminado.

## ✅ Comprueba que lo entendiste

1. Recibes `foto.jpg` y no abre. ¿Cuál es tu primer comando?
2. ¿Por qué un buen *write-up* incluye los intentos fallidos?
3. ¿Qué habilidad de un CTF **no** alcanza para trabajar en defensa?

[← Informar hallazgos](02-informar-hallazgos.md) · [Siguiente: Integrar y sustentar →](04-integrar-y-sustentar.md)
