# 📋 Rúbrica de evaluación - Semana 09

**Seguridad de software I** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## 📊 Distribución

| Evidencia | Peso | Cómo se obtiene |
| --- | ---: | --- |
| 🧠 Conocimiento | 30 | Quiz (15) y sustentación (15) en la clase siguiente |
| 💪 Desempeño | 40 | Ejercicios guiados y sus preguntas |
| 📦 Producto | 30 | Proyecto: incremento 1 (18) e incremento 2 (12) |

## 🧠 Conocimiento (30)

| Criterio | Logrado (100 %) | En proceso (60 %) | No logrado (0 %) |
| --- | --- | --- | --- |
| Inyección | Explica la causa y por qué los parámetros la eliminan | Sabe usar parámetros sin explicar la causa | Propone filtrar comillas |
| XSS y CSRF | Distingue dónde corre el atacante y qué defensa corresponde | Las distingue sin justificar la defensa | Las confunde |
| Detección | Sigue un dato de fuente a sumidero en código que no conoce | Encuentra fallas solo con ayuda de las pruebas | Confía en que la herramienta lo dirá |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 Inyección SQL | 16 | Consultas escritas en el paso 2; ataques corregidos, incluido el orden |
| 02 XSS | 12 | Los tres tipos corregidos en su origen; CSP probada por separado |
| 03 CSRF | 12 | Explica qué detuvo cada defensa |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: inyección | 10 | Pasa `TestInyeccion`; halló la de segundo orden |
| Incremento 1: esquema y hallazgos | 8 | Pasa `TestEsquema`; hallazgos con entrada que los demuestra |
| Incremento 2: navegador | 8 | Pasa `TestNavegador` |
| Incremento 2: prueba propia | 4 | Falla en el original; es un abuso de su dominio |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
