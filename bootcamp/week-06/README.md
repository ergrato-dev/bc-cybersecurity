# 🔑 Semana 06: Cifrado asimétrico y PKI

![Un par de claves sirve para cifrar en una dirección y firmar en la otra](0-assets/01-dos-usos.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Decidir qué clave se usa para cifrar, descifrar, firmar y verificar
- Explicar RSA y Diffie-Hellman con números pequeños y sus límites
- Verificar firmas sin caer en los errores comunes
- Montar una autoridad de certificación y explicar una cadena de confianza
- Emitir documentos firmados que un tercero pueda comprobar

## 📚 Requisitos previos

- [Semana 04](../week-04/README.md): hash y HMAC
- [Semana 05](../week-05/README.md): AES-GCM y cifrado de sobre
- Aritmética de residuos: `17 mod 5 = 2`
- [Entorno de prácticas](../../labs/README.md)

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Claves públicas y RSA](1-teoria/01-claves-publicas.md) | Pares de claves, RSA, cifrado híbrido, curvas | 45 min |
| 2 | [Diffie-Hellman](1-teoria/02-diffie-hellman.md) | Acuerdo de claves, secreto hacia adelante, intermediario | 45 min |
| 3 | [Firmas digitales](1-teoria/03-firmas-digitales.md) | Garantías, Ed25519, errores al verificar | 45 min |
| 4 | [Certificados y PKI](1-teoria/04-certificados-y-pki.md) | X.509, cadena, emisión, revocación | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [RSA y Diffie-Hellman](2-ejercicios/01-rsa-y-diffie-hellman/README.md) | Robar una clave pequeña y ponerse en medio de un acuerdo | 75 min |
| 2 | [Firmas](2-ejercicios/02-firmas/README.md) | Firmar con OpenSSL y corregir un instalador | 60 min |
| 3 | [Una CA propia](2-ejercicios/03-ca-propia/README.md) | Emitir certificados y provocar los errores del navegador | 75 min |

### 3. Proyecto (3,5 horas)

[Documentos firmados](3-proyecto/README.md): firmar documentos de tu dominio y comprobar quién firmó, con qué autorización y si seguía vigente.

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

No instales la CA de práctica en equipos propios ni ajenos, y no intentes interceptar conexiones de otras personas: hacerlo sin autorización es delito. Los ataques de esta semana usan números y claves que generas tú.

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| [Semana 05](../week-05/README.md) | [🏠 Bootcamp](../README.md) | [Semana 07](../week-07/README.md) |

<p align="center"><em>Semana 6 de 16 • Cifrado asimétrico y PKI</em></p>
