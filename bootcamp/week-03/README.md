# 🎣 Semana 03: Phishing e ingeniería social

![Fases de un engaño y control que corta cada una](0-assets/01-fases-del-engano.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Reconocer las palancas y fases de un engaño en correo, mensajes y llamadas
- Interpretar encabezados y resultados de SPF, DKIM y DMARC, con sus límites
- Detectar dominios que imitan a otros y explicar los errores de la detección
- Verificar un pedido fuera de banda, aunque la voz o el video parezcan reales
- Responder y reportar un incidente conservando evidencia

## 📚 Requisitos previos

- [Semana 02](../week-02/README.md): factores, passkeys y recuperación de cuentas
- Python básico y el [entorno de prácticas](../../labs/README.md)

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Ingeniería social](1-teoria/01-ingenieria-social.md) | Fases, palancas, variantes, límites legales | 45 min |
| 2 | [Señales técnicas de un correo](1-teoria/02-senales-tecnicas.md) | Encabezados, SPF, DKIM, DMARC, dominios, adjuntos | 45 min |
| 3 | [Fraude con IA](1-teoria/03-fraude-con-ia.md) | Deepfakes, verificación fuera de banda, prompt injection | 45 min |
| 4 | [Reportar y responder](1-teoria/04-reportar-y-responder.md) | Primeras acciones, evidencia, canales en Colombia | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Analizar correos](2-ejercicios/01-analizar-correos/README.md) | Clasificar cuatro muestras a partir de su evidencia | 75 min |
| 2 | [Dominios parecidos](2-ejercicios/02-dominios-parecidos/README.md) | Programar tres detecciones y medir sus errores | 75 min |
| 3 | [Simulacro de respuesta](2-ejercicios/03-simulacro-de-respuesta/README.md) | Decidir y reportar en un caso con voz clonada | 60 min |

### 3. Proyecto (3,5 horas)

[Triaje de mensajes sospechosos](3-proyecto/README.md): herramienta que ordena reportes por riesgo y procedimiento de una página para tu dominio.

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

No envíes mensajes de prueba a nadie, ni siquiera «en broma». Todo el material usa dominios `.example`. Un simulacro real exige autorización escrita. Suplantar un sitio para capturar datos personales es delito en Colombia (Ley 1273 de 2009, artículo 269G).

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| [Semana 02](../week-02/README.md) | [🏠 Bootcamp](../README.md) | [Semana 04](../week-04/README.md) |

<p align="center"><em>Semana 3 de 16 • Phishing e ingeniería social</em></p>
