# 🔟 OWASP Top 10:2025

## 🎯 Objetivos

- Ubicar en la lista lo estudiado hasta ahora.
- Usar el Top 10 como lo que es: un punto de partida.
- Pasar de una categoría a un requisito que se pueda comprobar.

## 1. Qué es

**OWASP** es una comunidad abierta dedicada a la seguridad del software. Cada pocos años publica las diez categorías de riesgo más importantes en aplicaciones web, con datos de miles de aplicaciones y una encuesta a profesionales.

![OWASP Top 10:2025 y dónde lo estudias](../0-assets/01-top10.svg)

| | Categoría | En pocas palabras | Semana |
| --- | --- | --- | --- |
| A01 | Broken Access Control | Hacer o ver lo que no te corresponde | 10 |
| A02 | Security Misconfiguration | Valores de fábrica, permisos de más | 10, 11 |
| A03 | Software Supply Chain Failures | Dependencias y procesos comprometidos | 12 |
| A04 | Cryptographic Failures | Datos sin cifrar o mal cifrados | 04 a 08 |
| A05 | Injection | Datos que se vuelven instrucciones | 09 |
| A06 | Insecure Design | El plan ya tenía la falla | 01, 10 |
| A07 | Authentication Failures | Suplantar a alguien | 02 |
| A08 | Software or Data Integrity Failures | Confiar en código o datos sin verificar | 06, 12 |
| A09 | Security Logging and Alerting Failures | Nadie se enteró | 14 |
| A10 | Mishandling of Exceptional Conditions | Fallar de forma insegura | 10 |

## 2. Qué cambió frente a 2021

- **Configuración** subió del quinto al segundo lugar. Hay más nube, más contenedores y más opciones que equivocar.
- **Cadena de suministro** amplió la antigua categoría de componentes vulnerables. Ahora incluye el proceso de construcción y publicación.
- **Condiciones excepcionales** es nueva: qué hace el programa cuando algo sale mal.
- **SSRF** dejó de ser una categoría y pasó a control de acceso.
- **Inyección** bajó al quinto lugar. No porque sea menos grave: los marcos de trabajo protegen más por defecto.

Si encuentras un recurso que pone la inyección en primer lugar, es de 2017 o anterior.

## 3. Lo que no es

- **No es una lista de verificación completa.** Son categorías amplias. «Cumplimos el Top 10» no se puede comprobar.
- **No está ordenado por tu riesgo.** Para una aplicación de salud, un fallo de acceso pesa distinto que para un blog.
- **No cubre todo.** Las reglas de tu negocio —un descuento que se aplica dos veces— no aparecen.

Hay listas hermanas: APIs (2023), aplicaciones con modelos de lenguaje (2025), móviles.

## 4. De la categoría al requisito

Para comprobar se usa **ASVS**, el estándar de verificación de OWASP: cientos de requisitos concretos, por niveles. Compara:

| Nivel de detalle | Ejemplo |
| --- | --- |
| Categoría | A01: control de acceso roto |
| Requisito | Cada operación sobre un registro comprueba que pertenece a quien la pide |
| Prueba | `GET /facturas/82` con la sesión de Ana, dueña de la 81, responde 404 |

Solo la última fila se puede ejecutar en cada cambio. El trabajo de esta semana es llegar hasta ahí.

## 5. Diseño inseguro

A06 merece atención, porque **no se corrige programando mejor**. Un ejemplo: para recuperar la cuenta, el sistema pregunta «¿cómo se llama tu mascota?». El código puede ser perfecto y la idea sigue siendo mala: la respuesta está en una red social.

La herramienta es la de la semana 01: **modelar amenazas** antes de construir. Una pregunta sencilla por cada función: *¿cómo abusaría de esto alguien con una cuenta legítima?*

## ✅ Comprueba que lo entendiste

1. ¿En qué categoría pondrías una base de datos con la clave de fábrica?
2. Un proveedor afirma «cumplimos OWASP Top 10». ¿Qué le pedirías?
3. Da un ejemplo de diseño inseguro en tu dominio con un código impecable.

[← Semana](../README.md) · [Siguiente: Control de acceso →](02-control-de-acceso.md)
