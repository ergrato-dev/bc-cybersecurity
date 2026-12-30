# 📋 Rúbrica de evaluación - Semana 05

**Cifrado simétrico** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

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
| Cifrado y clave | Explica por qué la seguridad depende de la clave y no del secreto del algoritmo | Lo afirma sin razones | Confía en algoritmos secretos |
| Modo y nonce | Explica qué revela ECB y qué pasa al repetir un nonce | Explica una de las dos | No distingue los modos |
| Claves | Explica DEK y KEK y qué ocurre al cambiar la contraseña | Las nombra sin relacionarlas | Usa la contraseña como clave |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 ECB y patrones | 12 | `repeated_blocks` distingue los modos; traslada el riesgo a una tabla |
| 02 GCM y el nonce | 14 | Recuperó el mensaje, lo corrigió y halló los cuatro errores |
| 03 Archivos y discos | 14 | Alteró la orden sin la clave; relaciona keyslots con cifrado de sobre |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: claves y ranuras | 9 | Deriva, crea y abre ranuras; nada se repite entre ejecuciones |
| Incremento 1: cifrado de datos | 9 | Pasa el resto de `TestCifrado`; explica los datos asociados |
| Incremento 2: ranuras adicionales | 7 | Pasa `TestRanuras`; los datos no cambian |
| Incremento 2: decisiones y recuperación | 5 | Otra persona abrió la copia; prueba propia |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
