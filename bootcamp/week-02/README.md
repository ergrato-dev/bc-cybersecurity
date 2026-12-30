# 🔑 Semana 02: Seguridad de cuentas

![Comparación entre un inicio de sesión con passkey y un intento de phishing](0-assets/01-passkey-vs-phishing.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Diferenciar identificación, autenticación y autorización, y reconocer factores distintos
- Evaluar contraseñas con entropía y con las reglas vigentes de NIST SP 800-63B-4
- Implementar y verificar códigos TOTP, incluida la protección contra reutilización
- Explicar por qué una passkey resiste el phishing y un código de seis dígitos no
- Justificar la política de acceso de un sistema según el daño posible

## 📚 Requisitos previos

- [Semana 01](../week-01/README.md): triada CIA y threat modeling
- Python básico: funciones, clases y diccionarios
- Docker con Docker Compose para el [entorno de prácticas](../../labs/README.md)

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Autenticación y factores](1-teoria/01-autenticacion-y-factores.md) | Factores, ataques a cuentas, niveles de garantía, recuperación | 45 min |
| 2 | [Contraseñas y gestores](1-teoria/02-contrasenas-y-gestores.md) | Entropía, reglas actuales, k-anonimato, gestores | 45 min |
| 3 | [MFA y códigos temporales](1-teoria/03-mfa-y-totp.md) | TOTP por dentro, SIM swap, fatiga, códigos de recuperación | 45 min |
| 4 | [Passkeys](1-teoria/04-passkeys.md) | WebAuthn, resistencia al phishing, sincronización | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Fuerza y filtraciones](2-ejercicios/01-fuerza-y-filtraciones/README.md) | Medir entropía y consultar filtraciones sin revelar la clave | 60 min |
| 2 | [Construir un TOTP](2-ejercicios/02-construir-totp/README.md) | Implementar el RFC 6238 y compararlo con tu teléfono | 75 min |
| 3 | [Passkey contra phishing](2-ejercicios/03-passkey-contra-phishing/README.md) | Simular el protocolo y agregar las comprobaciones que faltan | 75 min |

### 3. Proyecto (3,5 horas)

[Acceso seguro para tu dominio](3-proyecto/README.md): política de contraseñas, freno a los intentos y segundo factor, con justificación para tu dominio.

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

Prueba solo con tus propias cuentas y con claves inventadas. Intentar entrar a una cuenta ajena, aunque «solo sea para ver», es acceso abusivo a un sistema informático y en Colombia es delito (Ley 1273 de 2009, artículo 269A).

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| [Semana 01](../week-01/README.md) | [🏠 Bootcamp](../README.md) | [Semana 03](../week-03/README.md) |

<p align="center"><em>Semana 2 de 16 • Seguridad de cuentas</em></p>
