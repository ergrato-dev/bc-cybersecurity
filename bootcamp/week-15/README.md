# 🛰️ Semana 15: Contenedores, nube y LLM

![El modelo pide; el código decide](0-assets/04-inyeccion.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Explicar qué aísla un contenedor y reducir sus permisos
- Leer y corregir políticas de permisos en la nube
- Guardar secretos y responder cuando uno se publica
- Reconocer los riesgos del OWASP Top 10 for LLM Applications 2025
- Diseñar un asistente seguro aunque el modelo se equivoque

## 📚 Requisitos previos

- [Semana 10](../week-10/README.md): control de acceso y SSRF
- [Semana 09](../week-09/README.md): inyección y XSS
- [Semana 12](../week-12/README.md): imágenes y dependencias
- [Laboratorio](../../labs/README.md) y Docker en tu terminal

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Contenedores](1-teoria/01-contenedores.md) | Aislamiento, privilegios, imágenes | 45 min |
| 2 | [Nube](1-teoria/02-nube.md) | Responsabilidad compartida, permisos, identidades | 45 min |
| 3 | [Secretos](1-teoria/03-secretos.md) | Dónde guardarlos, qué hacer si se publican | 45 min |
| 4 | [Aplicaciones con LLM](1-teoria/04-llm.md) | Inyección de instrucciones, OWASP 2025, diseño | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Contenedores](2-ejercicios/01-contenedores/README.md) | Quitar permisos y recuperar una clave de una capa | 80 min |
| 2 | [Permisos](2-ejercicios/02-permisos/README.md) | Programar un evaluador de políticas de nube | 55 min |
| 3 | [Asistente](2-ejercicios/03-asistente/README.md) | Atacar y rediseñar un asistente simulado | 75 min |

### 3. Proyecto (3,5 horas)

[Desplegar un asistente sin regalar el servidor](3-proyecto/README.md): auditar y corregir un despliegue, y construir la compuerta que decide qué puede hacer el modelo.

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

No pruebes inyecciones en asistentes de empresas sin autorización: puede ser acceso abusivo (Ley 1273 de 2009). No envíes datos personales ni secretos a un modelo externo. El de esta semana es simulado y local.

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| [Semana 14](../week-14/README.md) | [🏠 Bootcamp](../README.md) | [Semana 16](../week-16/README.md) |

<p align="center"><em>Semana 15 de 16 • Contenedores, nube y LLM</em></p>
