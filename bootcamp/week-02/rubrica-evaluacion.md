# 📋 Rúbrica de evaluación - Semana 02

**Seguridad de cuentas** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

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
| Factores y ataques | Asocia cada ataque con el control que lo frena y explica por qué | Asocia la mayoría, sin explicar | No distingue factores |
| Contraseñas | Aplica las reglas de NIST y explica la entropía con un ejemplo | Repite las reglas sin justificarlas | Defiende reglas retiradas |
| TOTP y passkeys | Explica ambos y la diferencia frente al phishing | Explica solo uno | No los diferencia |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 Fuerza y filtraciones | 12 | `split_hash` correcto; explica qué dato salió del equipo |
| 02 Construir un TOTP | 14 | Vectores de los RFC correctos; calcula el segundo de vencimiento |
| 03 Passkey contra phishing | 14 | Casos 2 a 5 rechazados; dice qué frena cada comprobación |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: política de contraseñas | 7 | Pasa `TestPassword`; no exige composición |
| Incremento 1: freno de intentos | 7 | Pasa `TestThrottle`; explica el retraso creciente |
| Incremento 1: lista adaptada al dominio | 4 | Al menos 10 claves creíbles para el dominio |
| Incremento 2: TOTP e inicio completo | 6 | Pasa `TestTotp` y `TestLogin`; mensaje uniforme |
| Incremento 2: decisiones y prueba propia | 6 | Nivel y recuperación justificados; prueba con sentido |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
