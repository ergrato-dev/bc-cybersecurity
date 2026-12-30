# 📋 Rúbrica de evaluación - Semana 04

**Hashing** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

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
| Propiedades del hash | Distingue preimagen y colisión, con sus costos | Las nombra sin distinguirlas | Confunde hash con cifrado |
| Sal y costo | Explica qué resuelve cada una y qué no | Explica una | Cree que la sal hace lento el ataque a un usuario |
| HMAC | Explica por qué un hash solo no basta y cómo se frena la repetición | Explica una de las dos | No distingue hash de HMAC |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 Avalancha y colisiones | 12 | Colisión de 32 bits propia; falsificó la comprobación y explicó el límite |
| 02 Ataque de diccionario | 14 | Tabla con mediciones; regla que recupera `Futbol2026` |
| 03 Argon2id y HMAC | 14 | Parámetros justificados; los cinco casos correctos |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: registro y verificación | 8 | Hashes distintos para la misma clave; rechaza esquemas viejos |
| Incremento 1: migración | 10 | Pasa el resto de `TestStore`; explica la diferencia entre envolver y migrar |
| Incremento 2: manifiesto | 7 | Pasa `TestManifest`; comprueba el HMAC primero |
| Incremento 2: decisiones y prueba propia | 5 | Mediciones propias; archivos coherentes con el dominio |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
