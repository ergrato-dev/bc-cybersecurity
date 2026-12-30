# 🔒 Semana 08: HTTPS/TLS y transición poscuántica

![Los cuatro pasos del saludo de TLS 1.3](0-assets/01-saludo.svg)

## 🎯 Objetivos de aprendizaje

Al finalizar esta semana, serás capaz de:

- Explicar el saludo de TLS 1.3 y qué queda a la vista
- Desplegar HTTPS con HSTS y cookies seguras
- Corregir clientes que cifran sin verificar con quién hablan
- Usar ML-KEM y ML-DSA y explicar por qué se combinan con curvas
- Priorizar una migración con un inventario

## 📚 Requisitos previos

- [Semana 06](../week-06/README.md): Diffie-Hellman, firmas y certificados
- Peticiones y cabeceras HTTP
- [Entorno de prácticas](../../labs/README.md)

## 📝 Contenidos

### 1. Teoría (3 horas)

| # | Tema | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Cómo funciona TLS](1-teoria/01-tls.md) | Saludo, versiones, qué se ve desde fuera | 45 min |
| 2 | [HTTPS en producción](1-teoria/02-https-en-produccion.md) | HSTS, despliegue, verificación en el código | 45 min |
| 3 | [La amenaza cuántica y ML-KEM](1-teoria/03-amenaza-cuantica.md) | Shor, FIPS 203 a 205, híbridos | 45 min |
| 4 | [Planear la migración](1-teoria/04-planear-la-migracion.md) | Inventario, prioridades, agilidad | 45 min |

### 2. Ejercicios guiados (3,5 horas)

| # | Ejercicio | Descripción | Duración |
| --- | --- | --- | --- |
| 1 | [Espiar HTTP y HTTPS](2-ejercicios/01-espiar-http-y-https/README.md) | Ver lo que TLS oculta y lo que no | 75 min |
| 2 | [Verificar de verdad](2-ejercicios/02-verificar-de-verdad/README.md) | Corregir un cliente que acepta impostores | 60 min |
| 3 | [Poscuántica en la terminal](2-ejercicios/03-poscuantica/README.md) | ML-KEM, ML-DSA y sus tamaños | 75 min |

### 3. Proyecto (3,5 horas)

[Auditor de TLS y plan poscuántico](3-proyecto/README.md): revisar la conexión de un sitio y ordenar la migración de los sistemas de tu dominio.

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

Espía solo tus propias conexiones, dentro del contenedor. Consultar un sitio público con una petición normal es aceptable; lanzar pruebas contra sitios ajenos requiere autorización escrita.

## 🔗 Navegación

| ⬅️ Anterior | Inicio | Siguiente ➡️ |
| :---: | :---: | :---: |
| [Semana 07](../week-07/README.md) | [🏠 Bootcamp](../README.md) | [Semana 09](../week-09/README.md) |

<p align="center"><em>Semana 8 de 16 • HTTPS/TLS y transición poscuántica</em></p>
