# 🛂 Semana 10: Seguridad de software II

![Los cuatro controles por los que pasa cada petición a una API](0-assets/03-controles-api.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Usar el OWASP Top 10:2025 como punto de partida y convertirlo en pruebas
- Detectar y corregir fallas de control de acceso horizontales y verticales
- Centralizar una política que niegue por defecto
- Controlar campos, límites y tokens en una API
- Evitar SSRF y diseñar programas que fallen cerrados

## 📚 Requisitos previos

- [Semana 09](../week-09/README.md): inyección, XSS, CSRF y pruebas de seguridad
- [Semana 01](../week-01/README.md): modelado de amenazas
- Métodos y códigos HTTP, JSON
- [Laboratorio web](../../labs/README.md)

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [OWASP Top 10:2025](1-teoria/01-owasp-top-10.md) | Categorías, cambios, de la categoría a la prueba | 45 min |
| 2 | [Control de acceso](1-teoria/02-control-de-acceso.md) | IDOR, roles, negar por defecto, matriz | 45 min |
| 3 | [APIs seguras](1-teoria/03-apis.md) | Campos, límites, tokens, CORS | 45 min |
| 4 | [Configuración, SSRF y errores](1-teoria/04-configuracion-ssrf-y-errores.md) | Valores de fábrica, listas cerradas, fallar cerrado | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Control de acceso](2-ejercicios/01-control-de-acceso/README.md) | Recorrer y corregir una API de citas | 75 min |
| 2 | [Campos y límites](2-ejercicios/02-campos-y-limites/README.md) | Asignación masiva y fuerza bruta de un código | 75 min |
| 3 | [SSRF y errores](2-ejercicios/03-ssrf-y-errores/README.md) | Leer lo interno a través del servidor y cerrarlo | 60 min |

### 3. Proyecto (3,5 horas)

[Una API con permisos](3-proyecto/README.md): escribir la política de acceso de tu dominio, aplicarla en cada ruta y agregar límites y auditoría.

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

Cambiar un número en la dirección de un sitio ajeno para ver datos de otra persona es acceso abusivo (Ley 1273 de 2009), aunque el sistema responda. Practica solo en el laboratorio y reporta por el canal del sitio lo que encuentres por accidente.

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| [Semana 09](../week-09/README.md) | [🏠 Bootcamp](../README.md) | Semana 11 (pendiente) |

<p align="center"><em>Semana 10 de 16 • Seguridad de software II</em></p>
