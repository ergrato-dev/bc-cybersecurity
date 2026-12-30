# 🔐 Semana 05: Cifrado simétrico

![La misma clave cifra y descifra con AES](0-assets/01-simetrico.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Explicar qué protege el cifrado simétrico y qué queda fuera
- Reconocer un modo inseguro y usar cifrado autenticado con nonces únicos
- Obtener claves del azar o de una contraseña y administrarlas con cifrado de sobre
- Elegir el nivel de cifrado según la amenaza
- Construir una copia de seguridad cifrada y comprobar que se recupera

## 📚 Requisitos previos

- [Semana 04](../week-04/README.md): hash, sal, Argon2id y HMAC
- Python básico: bytes, diccionarios y archivos
- [Entorno de prácticas](../../labs/README.md): esta semana usa `cryptography`, `gpg` y `cryptsetup`

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Cifrado simétrico](1-teoria/01-cifrado-simetrico.md) | Kerckhoffs, XOR, AES, ChaCha20 | 45 min |
| 2 | [Modos y autenticación](1-teoria/02-modos-y-autenticacion.md) | ECB, CBC, CTR, GCM y el nonce | 45 min |
| 3 | [Administrar claves](1-teoria/03-administrar-claves.md) | Azar, KDF, cifrado de sobre, rotación | 45 min |
| 4 | [Datos en reposo](1-teoria/04-datos-en-reposo.md) | Disco, archivo, campo, copias 3-2-1 | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [ECB y patrones](2-ejercicios/01-ecb-y-patrones/README.md) | Reconocer una imagen cifrada y detectar ECB | 60 min |
| 2 | [GCM y el nonce](2-ejercicios/02-gcm-y-nonce/README.md) | Recuperar un mensaje sin la clave y corregir el error | 75 min |
| 3 | [Archivos y discos](2-ejercicios/03-archivos-y-discos/README.md) | OpenSSL, GPG y LUKS | 75 min |

### 3. Proyecto (3,5 horas)

[Copia de seguridad cifrada](3-proyecto/README.md): cifrar una exportación de tu dominio, con cambio de contraseña y código de recuperación.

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

Cifra solo archivos y equipos tuyos o con autorización de su dueño. Antes de cifrar algo real, guarda una copia y la clave de recuperación: sin ella, los datos se pierden.

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| [Semana 04](../week-04/README.md) | [🏠 Bootcamp](../README.md) | [Semana 06](../week-06/README.md) |

<p align="center"><em>Semana 5 de 16 • Cifrado simétrico</em></p>
