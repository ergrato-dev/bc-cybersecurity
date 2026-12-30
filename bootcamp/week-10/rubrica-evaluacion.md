# 📋 Rúbrica de evaluación - Semana 10

**Seguridad de software II** · 100 puntos · Mínimo 70 % en cada tipo de evidencia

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
| OWASP Top 10 | Ubica un caso nuevo y lo convierte en una prueba | Ubica el caso sin prueba | Lo trata como lista de cumplimiento |
| Control de acceso | Distingue 401, 403 y 404, y horizontal de vertical, con ejemplos propios | Distingue parte | Confunde autenticación con autorización |
| Fallar cerrado y SSRF | Explica por qué fallan las listas de prohibidos y cuándo fallar abierto | Explica una de las dos | Prefiere no bloquear ante un error |

## 💪 Desempeño (40)

| Ejercicio | Puntos | Se verifica |
| --- | --- | --- |
| 01 Control de acceso | 14 | La matriz pasa completa; una sola función decide |
| 02 Campos y límites | 14 | Listas cerradas en ambos sentidos; ataque frenado y límite global criticado |
| 03 SSRF y errores | 12 | Intentos internos rechazados; permiso que falla cerrado |

## 📦 Producto (30)

| Criterio | Puntos | Se verifica |
| --- | --- | --- |
| Incremento 1: política | 9 | Pasa `TestPolitica`; niega lo desconocido |
| Incremento 1: rutas | 9 | Pasa `TestRutas`; ninguna ruta decide por su cuenta |
| Incremento 2: controles | 8 | Pasa `TestControles` |
| Incremento 2: decisiones y prueba propia | 4 | Abuso coherente con su dominio |

En la jornada nocturna hay un solo incremento: vale 30 puntos y reúne los mismos criterios.

## Reglas

- Si el código no se ejecuta, los criterios que dependen de él valen 0.
- Durante la sustentación se pide un cambio pequeño sobre tu propia entrega.
- No incluyas contraseñas, claves ni datos personales reales. Si aparecen, la entrega se devuelve para retirarlos.

[← Volver a la semana](README.md)
