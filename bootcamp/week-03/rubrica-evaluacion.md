# 📋 Rúbrica de evaluación - Semana 03

**Phishing e ingeniería social** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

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
| Palancas y variantes | Las identifica en un caso nuevo y propone dónde cortarlo | Las nombra sin aplicarlas | Las confunde |
| Autenticación de correo | Explica qué comprueba cada mecanismo y qué no garantiza | Explica uno o dos | Cree que «pass» significa seguro |
| Verificación y reporte | Verifica por un canal independiente y ordena las acciones | Verifica por el mismo canal | No verifica |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 Analizar correos | 14 | `defang` y aviso de `Reply-To` correctos; cada veredicto cita una señal |
| 02 Dominios parecidos | 14 | Esqueleto completo; un falso positivo y uno negativo propios |
| 03 Simulacro de respuesta | 12 | Cuatro decisiones razonadas, reporte y regla que incluye a la gerencia |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: señales de identidad | 14 | Pasa `TestIdentidad`; explica cada peso |
| Incremento 1: dominios de confianza | 4 | Tres dominios `.example` coherentes con el dominio asignado |
| Incremento 2: contenido y nivel | 5 | Pasa `TestContenido`; expresiones propias |
| Incremento 2: muestras y prueba propia | 3 | Una legítima y una sospechosa, creíbles e inventadas |
| Incremento 2: procedimiento | 4 | Una página clara, con canal de verificación independiente |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
