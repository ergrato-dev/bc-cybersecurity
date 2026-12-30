# 🧬 Semana 04: Hashing

![Comparación bit a bit del SHA-256 de dos textos casi iguales](0-assets/01-avalancha.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Explicar las propiedades de un hash y elegir un algoritmo vigente
- Medir qué aporta la sal y qué aporta un hash lento frente a un ataque de diccionario
- Guardar contraseñas con Argon2id y justificar sus parámetros con mediciones
- Migrar un almacén heredado sin conocer las contraseñas
- Usar HMAC para detectar alteraciones y repeticiones

## 📚 Requisitos previos

- [Semana 02](../week-02/README.md): entropía, k-anonimato y TOTP
- Python básico: archivos, diccionarios y clases
- [Entorno de prácticas](../../labs/README.md): esta semana usa `argon2-cffi`, `openssl` y `john`

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Funciones hash](1-teoria/01-funciones-hash.md) | Propiedades, colisiones, algoritmos vigentes y retirados | 45 min |
| 2 | [Ataques a hashes](1-teoria/02-ataques-a-hashes.md) | Diccionario, reglas, rainbow tables, sal | 45 min |
| 3 | [Guardar contraseñas](1-teoria/03-guardar-contrasenas.md) | Argon2id, parámetros, pepper, migración | 45 min |
| 4 | [Integridad y HMAC](1-teoria/04-integridad-y-hmac.md) | Límite del hash, HMAC, repetición, claves | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Avalancha y colisiones](2-ejercicios/01-avalancha-y-colisiones/README.md) | Verificar archivos y encontrar una colisión de 32 bits | 60 min |
| 2 | [Ataque de diccionario](2-ejercicios/02-ataque-de-diccionario/README.md) | Medir sal y lentitud; auditar un hash propio con John | 75 min |
| 3 | [Argon2id y HMAC](2-ejercicios/03-argon2id-y-hmac/README.md) | Calibrar parámetros y proteger un aviso de pago | 75 min |

### 3. Proyecto (3,5 horas)

[Credenciales e integridad](3-proyecto/README.md): migrar un almacén de contraseñas heredado y detectar cambios en archivos de tu dominio.

### 4. Recursos y glosario

- [Documentación oficial](4-recursos/webgrafia/README.md)
- [Libros y guías gratuitos](4-recursos/ebooks-free/README.md)
- [Glosario](5-glosario/README.md): de aquí salen las preguntas del quiz de la siguiente clase
- [Rúbrica de evaluación](rubrica-evaluacion.md)

## ⏱️ Distribución del tiempo

| Actividad | Tiempo |
| --- | --- |
| Teoría | 3 h |
| Ejercicios | 3,5 h |
| Proyecto | 3,5 h |
| **Total** | **10 h** |

## 📌 Entregables

1. Ejercicios resueltos, con las respuestas a las preguntas de cada paso.
2. Proyecto, con `USO-IA.md`.
3. Quiz y sustentación en la clase siguiente. Lo que no puedas explicar o modificar en vivo no suma.

## ⚠️ Nota ética

Recupera contraseñas solo de hashes que generaste tú. Auditar un sistema ajeno exige autorización escrita. No descargues bases filtradas: contienen datos personales robados.

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| [Semana 03](../week-03/README.md) | [🏠 Bootcamp](../README.md) | [Semana 05](../week-05/README.md) |

<p align="center"><em>Semana 4 de 16 • Hashing</em></p>
