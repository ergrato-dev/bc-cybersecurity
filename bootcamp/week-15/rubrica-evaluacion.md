# 📋 Rúbrica de evaluación - Semana 15

**Contenedores, nube y LLM** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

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
| Contenedores | Explica qué comparten y qué estorba cada restricción | Enumera restricciones | Cree que equivale a una máquina virtual |
| Nube y secretos | Evalúa una política nueva y ordena la respuesta a una clave publicada | Resuelve una de las dos | Borra la clave del código sin revocarla |
| LLM | Explica por qué filtrar no basta y dónde van los permisos | Describe la inyección | Confía en las instrucciones del modelo |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 Contenedores | 14 | Permisos comparados; clave recuperada e imagen sin rastro |
| 02 Permisos | 12 | Evaluador correcto; política reducida y probada |
| 03 Asistente | 14 | Filtro evadido; diseño que no envía a extraños |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: auditor | 9 | Pasa `TestAuditor` |
| Incremento 1: despliegue | 9 | Pasa `TestDespliegue` y arranca en vivo |
| Incremento 2: compuerta | 8 | Pasa `TestCompuerta` y su prueba propia |
| Incremento 2: decisiones | 4 | Combinación peligrosa reducida y riesgo restante |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
