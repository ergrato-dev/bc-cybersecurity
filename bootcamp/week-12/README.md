# 🔗 Semana 12: Vulnerabilidades y cadena de suministro

![Tres preguntas que convierten un hallazgo en un plazo](0-assets/02-priorizar.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Leer un CVE y un vector CVSS
- Priorizar con gravedad, explotación y contexto
- Reconocer ataques a la cadena de suministro y aplicar cinco defensas
- Generar un SBOM y compararlo con fallas conocidas
- Escribir un plan de correcciones con plazos y excepciones que vencen

## 📚 Requisitos previos

- [Semana 04](../week-04/README.md): hashes
- [Semana 09](../week-09/README.md): encontrar y reportar fallas
- [Semana 01](../week-01/README.md): riesgo
- [Laboratorio](../../labs/README.md) e internet para un ejercicio

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [CVE y CVSS](1-teoria/01-cve-y-cvss.md) | Identificadores, vectores, qué no mide el número | 45 min |
| 2 | [Priorizar](1-teoria/02-priorizar.md) | KEV, EPSS, contexto, excepciones | 45 min |
| 3 | [Cadena de suministro](1-teoria/03-cadena-de-suministro.md) | Ataques, bloqueo, espera, procedencia | 45 min |
| 4 | [SBOM](1-teoria/04-sbom.md) | CycloneDX, cuándo generarlo, actualizar | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Puntuar](2-ejercicios/01-puntuar/README.md) | Programar CVSS 3.1 y comparar dos valoraciones | 70 min |
| 2 | [Dependencias](2-ejercicios/02-dependencias/README.md) | Alterar un hash, consultar fallas, detectar nombres parecidos | 80 min |
| 3 | [Priorizar](2-ejercicios/03-priorizar/README.md) | Ordenar diez hallazgos reales y justificar una excepción | 60 min |

### 3. Proyecto (3,5 horas)

[Inventario y plan de correcciones](3-proyecto/README.md): construir una herramienta que genera el SBOM, encuentra fallas y detiene una publicación riesgosa.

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

Saber que un sistema ajeno usa una versión vulnerable no autoriza a probarla. Si lo descubres, usa el canal de reporte de la organización (semana 09).

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| Semana 11 (pendiente) | [🏠 Bootcamp](../README.md) | [Semana 13](../week-13/README.md) |

<p align="center"><em>Semana 12 de 16 • Vulnerabilidades y cadena de suministro</em></p>
